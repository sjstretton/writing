-- part-headings.lua: for the joined paper (Parts 1 to 3). Run after quarto-xref.lua.
-- quarto-xref.lua numbers top-level sections "1 Title". Here the top level is a part,
-- so this filter rewrites "1 Title" as "Part 1: Title". Lower levels keep "1.1", "1.2", ...
function Header(h)
  if h.level == 1 and #h.content >= 2 and h.content[1].t == "Str" and h.content[1].text:match("^%d+$") then
    h.content[1] = pandoc.Str("Part " .. h.content[1].text .. ":")
  end
  return h
end
