"""Estimate crisis rates and factor loadings for the risk model of note 6.9 from public data.

Event k in country i, year t happens if a_k G_t + b_k C_it + noise < Phi^-1(p_k) (equation 1 of note 6.9).
Counts per year give a full likelihood once G_t is integrated out. Same-country correlation r_kl = a_k a_l + b_k b_l.
Needs numpy, scipy. python3 estimate.py -> estimates.json. Under a minute.
"""
import json, sys
from multiprocessing import Pool
import numpy as np
from scipy.stats import norm
from scipy.optimize import minimize
HX, HW = np.polynomial.hermite_e.hermegauss(40); HW = HW/HW.sum()
CX, CW = np.polynomial.hermite_e.hermegauss(24); CW = CW/CW.sum()
# after 2017: crashes by the same rule on World Bank yearly average rates; defaults from S&P's foreign-currency list
X18 = {"Angola": [2020], "Argentina": [2018, 2023], "Brazil": [2020], "Ethiopia": [2024], "Ghana": [2022], "Egypt": [2023], "Haiti": [2019], "Lao PDR": [2022],
       "Lebanon": [2023], "Nigeria": [2023], "Pakistan": [2023], "Sudan": [2018], "Suriname": [2021], "Syria": [2020], "Turkey": [2018], "Venezuela": [2018], "Yemen": [2019], "Zambia": [2020], "Sierra Leone": [2022], "Sri Lanka": [2022]}
S18 = {"Argentina": [2019], "Belize": [2020], "Ecuador": [2020], "Lebanon": [2020], "Suriname": [2020], "Zambia": [2020], "Sri Lanka": [2022], "Belarus": [2022], "Ukraine": [2022],
       "Ghana": [2022], "Russia": [2022], "El Salvador": [2023], "Cameroon": [2023], "Ethiopia": [2023]}
NEW = {"Armenia", "Azerbaijan", "Belarus", "Bosnia", "Eritrea", "Georgia", "Kazakhstan", "Kyrgyz Rep", "Moldova", "Serbia", "Tajikistan", "Turkmenistan", "Ukraine", "Uzbekistan", "Russia"}
CFA = {"Benin", "Burkina Faso", "Cameroon", "Central African Rep", "Chad", "Comoros", "Congo Rep", "Cote d'Ivoire", "Equatorial Guinea", "Gabon", "Guinea-Bissau", "Mali", "Niger", "Senegal", "Togo"}


def load(path="crises.csv"):
    P = {}
    for l in open(path).read().split("\n")[1:]:
        if l:
            c, x, s = l.split("|"); P[c] = ([int(v) for v in x.split()]+X18.get(c, []), [tuple(map(int, v.split(":"))) for v in s.split()]+[(y, y+2) for y in S18.get(c, [])])
    return P


def panel(P, y0, y1, step=1, drop=(), lag=0):
    """Cells per period: both at risk (n11, n10, n01, n00), only S at risk (k, n), only X at risk (k, n)."""
    out = []
    for t in range(y0, y1-step+2, step):
        yrs = range(t, t+step); a = np.zeros(4); b = np.zeros(2); c = np.zeros(2)
        for n, (x, s) in P.items():
            if n in drop or (n in NEW and t < 1992): continue
            s1 = any(v[0] in yrs for v in s); x1 = any(v+lag in yrs for v in x)
            rs = s1 or not any(v[0] < t <= v[1] for v in s); rx = x1 or not any(t-5 < v+lag < t for v in x)
            if rs and rx: a[(0 if x1 else 1) if s1 else (2 if x1 else 3)] += 1
            elif rs: b += (s1, 1)
            elif rx: c += (x1, 1)
        out.append(np.r_[a, b, c])
    return np.array(out)


def biv(h, k, r):
    """P(Z1<h, Z2<k) at correlation r, any sign; arrays h, k."""
    s = np.sqrt(abs(r)); d = np.sqrt(1-abs(r)); sg = np.sign(r) or 1
    return (norm.cdf((h[:, None]-s*CX)/d)*norm.cdf((k[:, None]-sg*s*CX)/d)*CW).sum(1)


def nll(th, D):
    pS, pX = norm.cdf(th[0]), norm.cdf(th[1]); aS, aX, r = np.tanh(th[2:5]); q = (r-aS*aX)/np.sqrt((1-aS**2)*(1-aX**2))
    if abs(q) > .97: return 1e6+1e4*abs(q)
    h, k = (th[0]-aS*HX)/np.sqrt(1-aS**2), (th[1]-aX*HX)/np.sqrt(1-aX**2)
    s, x = norm.cdf(h), norm.cdf(k); j = np.minimum(biv(h, k, q), np.minimum(s, x)*.99999)
    e = 1e-12; L = np.log(np.stack([j+e, s-j+e, x-j+e, np.maximum(1-s-x+j, e)]))
    ll = D[:, :4]@L+D[:, 4:5]*np.log(s+e)+(D[:, 5:6]-D[:, 4:5])*np.log(1-s+e)+D[:, 6:7]*np.log(x+e)+(D[:, 7:8]-D[:, 6:7])*np.log(1-x+e)
    m = ll.max(1); return -(m+np.log((np.exp(ll-m[:, None])*HW).sum(1))).sum()


def fit(D, x0=(-1.9, -1.6, .4, .4, .3)):
    o = minimize(nll, x0, args=(D,), method="Nelder-Mead", options=dict(maxiter=1500, xatol=2e-3, fatol=2e-3)); t = o.x; aS, aX, r = np.tanh(t[2:])
    return np.array([norm.cdf(t[0]), norm.cdf(t[1]), aS*(np.sign(aX) or 1), abs(aX), r]), t


def boot(D, t, B, block=4, seed=1):
    """Resample blocks of years (waves last several years)."""
    rng = np.random.default_rng(seed); n = len(D)
    idx = [(rng.integers(0, n, n//block+1)[:, None]+np.arange(block)).ravel()[:n] % n for _ in range(B)]
    with Pool() as pool: R = pool.starmap(fit, [(D[i], t) for i in idx])
    R = [r[0] for r in R]; return np.percentile(R, [5, 95], axis=0)


def vasicek(k, n, a0=.3):
    """One factor, yearly default counts: average rate and loading on the global factor."""
    k, n = np.asarray(k, float), np.asarray(n, float)
    def f(t):
        a = np.tanh(t[1]); p = norm.cdf((t[0]-a*HX)/np.sqrt(1-a*a)); ll = k[:, None]*np.log(p+1e-12)+(n-k)[:, None]*np.log(1-p+1e-12); m = ll.max(1); return -(m+np.log((np.exp(ll-m[:, None])*HW).sum(1))).sum()
    o = minimize(f, (norm.ppf(k.sum()/n.sum()), a0), method="Nelder-Mead"); return np.array([norm.cdf(o.x[0]), abs(np.tanh(o.x[1]))]), o.fun


def vboot(k, n, B, seed=2, block=3):
    k, n = np.asarray(k, float), np.asarray(n, float); rng = np.random.default_rng(seed); R = []
    for _ in range(B):
        i = (rng.integers(0, len(k), len(k)//block+1)[:, None]+np.arange(block)).ravel()[:len(k)] % len(k); R.append(vasicek(k[i], n[i])[0])
    return np.percentile(R, [5, 95], axis=0)


if __name__ == "__main__":
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 200; P = load(); out = {}
    names = ("pS", "pX", "aS", "aX", "rSX")
    for lab, kw in {"main 1976-2024": dict(y0=1976, y1=2024), "1990-2024": dict(y0=1990, y1=2024), "no CFA franc countries": dict(y0=1976, y1=2024, drop=CFA), "two-year windows": dict(y0=1976, y1=2023, step=2), "three-year windows": dict(y0=1977, y1=2024, step=3), "no Russia, Belarus, Cameroon": dict(y0=1976, y1=2024, drop={"Russia", "Belarus", "Cameroon"})}.items():
        D = panel(P, **kw); e, t = fit(D); ci = boot(D, t, B) if lab in ("main 1976-2024", "1990-2024", "three-year windows") else None
        out[lab] = {n: [round(float(v), 4)]+([round(float(ci[0][i]), 4), round(float(ci[1][i]), 4)] if ci is not None else []) for i, (n, v) in enumerate(zip(names, e))}
        out[lab]["counts"] = dict(S=int(D[:, 0].sum()+D[:, 1].sum()+D[:, 4].sum()), X=int(D[:, 0].sum()+D[:, 2].sum()+D[:, 6].sum()), both=int(D[:, 0].sum()), country_periods=int(D[:, :4].sum()+D[:, 5].sum()+D[:, 7].sum())); print(lab, out[lab], flush=True)
    G = json.load(open("gems.json"))
    for name in ("sovereign", "public", "private"):
        k, n = np.array(G[name]).T[1:]; e, _ = vasicek(k, n); ci = vboot(k, n, B); out["GEMs "+name] = dict(rate=[round(float(x), 4) for x in (e[0], ci[0][0], ci[1][0])], loading=[round(float(x), 3) for x in (e[1], ci[0][1], ci[1][1])]); print(name, out["GEMs "+name], flush=True)
    json.dump(out, open("estimates.json", "w"), indent=1)
