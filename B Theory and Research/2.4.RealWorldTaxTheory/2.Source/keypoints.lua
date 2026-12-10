-- keypoints.lua: boxes, cards and headline numbers for the whole paper and its summary.
-- Three kinds of Div, each drawn here for the PDF (Typst) and given a plain form in Word.
--
-- 1. A key-points box, in the look of the abstract box of the house working-paper format:
--        ::: {.keypoints}                      (or  ::: {.keypoints title="Key messages"})
--        **First point.** One or two sentences.
--        :::
--    Word: the paragraphs take the house "Abstract" style under an "Abstract Title" label.
--
-- 2. Numbered cards in two columns:
--        :::: {.keygrid title="Key messages"}
--        ::: {.msg}
--        **First message.** One or two sentences.
--        :::
--        ::::
--    Word: a label, then the messages as paragraphs in the "Abstract" style.
--
-- 3. A row of headline numbers. Each item of the list is a number in bold, then what it measures:
--        ::: {.stats}
--        - **36%** of multinational profit is booked in tax havens
--        :::
--    Word: a one-row table.
--
-- Listed under `filters:` in each master's YAML, so the house render script needs no change.

local BLUE = 'rgb("#1a5490")'
local GREY = 'rgb("#5f6b7a")'
local RULE = 'rgb("#c9d3df")'
local TINT = 'rgb("#f3f6fa")'
local SANS = '("Source Sans 3", "DejaVu Sans")'

local function typst(s) return pandoc.RawBlock("typst", s) end

local function label(title)
  return "#text(font: " .. SANS .. ', size: 9pt, weight: "semibold", fill: ' .. BLUE ..
         ", tracking: 0.06em, upper[" .. title .. "])"
end

local function styled(blocks, style)
  return pandoc.Div(blocks, pandoc.Attr("", {}, { ["custom-style"] = style }))
end

local function inlines_to_typst(inlines)
  return (pandoc.write(pandoc.Pandoc({ pandoc.Plain(inlines) }), "typst"):gsub("%s+$", ""))
end

local function keypoints(el)
  local title = el.attributes["title"] or "Key points"
  if quarto.doc.is_format("typst") then
    local out = pandoc.List()
    out:insert(typst(
      "#block(width: 100%, fill: " .. TINT .. ", inset: (x: 1.3em, top: 1.05em, bottom: 1.1em), " ..
      "stroke: (left: 2.5pt + " .. BLUE .. "), above: 1.3em, below: 1.8em, breakable: false)[\n" ..
      label(title) .. "\n#v(0.1em)\n" ..
      "#set text(size: 9.8pt)\n#set par(leading: 0.6em, spacing: 0.8em)"))
    out:extend(el.content)
    out:insert(typst("]"))
    return out
  elseif quarto.doc.is_format("docx") then
    return { styled({ pandoc.Para({ pandoc.Str(title) }) }, "Abstract Title"), styled(el.content, "Abstract") }
  end
end

local function keygrid(el)
  local title = el.attributes["title"] or "Key messages"
  local cards = pandoc.List()
  for _, b in ipairs(el.content) do
    if b.t == "Div" and b.classes:includes("msg") then cards:insert(b) end
  end
  if quarto.doc.is_format("typst") then
    local out = pandoc.List()
    out:insert(typst(
      "#block(width: 100%, above: 1.5em, below: 1.7em, breakable: false)[\n" .. label(title) .. "\n#v(0.35em)\n" ..
      "#grid(columns: (1fr, 1fr), column-gutter: 1.7em, row-gutter: 1.15em,"))
    for i, card in ipairs(cards) do
      out:insert(typst(
        "[#block(width: 100%, stroke: (top: 1.2pt + " .. BLUE .. "), inset: (top: 0.6em))[\n" ..
        "#grid(columns: (1.5em, 1fr), text(font: " .. SANS .. ', size: 15pt, weight: "semibold", fill: ' .. BLUE ..
        ")[" .. i .. "], [\n#set text(size: 9.7pt)\n#set par(justify: false, leading: 0.58em)"))
      out:extend(card.content)
      out:insert(typst("])]],"))
    end
    out:insert(typst(")]"))
    return out
  elseif quarto.doc.is_format("docx") then
    local body = pandoc.List()
    for _, card in ipairs(cards) do body:extend(card.content) end
    return { styled({ pandoc.Para({ pandoc.Str(title) }) }, "Abstract Title"), styled(body, "Abstract") }
  end
end

local function stats(el)
  local items = pandoc.List()
  for _, b in ipairs(el.content) do
    if b.t == "BulletList" then
      for _, item in ipairs(b.content) do
        local inl = pandoc.utils.blocks_to_inlines(item)
        local number, rest = pandoc.List(), pandoc.List()
        for j, x in ipairs(inl) do
          if j == 1 and x.t == "Strong" then number = x.content else rest:insert(x) end
        end
        while #rest > 0 and rest[1].t == "Space" do rest:remove(1) end
        items:insert({ number = number, rest = rest })
      end
    end
  end
  if #items == 0 then return nil end
  if quarto.doc.is_format("typst") then
    local cells = {}
    for _, it in ipairs(items) do
      cells[#cells + 1] =
        "[#block(width: 100%, stroke: (left: 1.2pt + " .. RULE .. "), inset: (left: 0.8em, y: 0.15em))[\n" ..
        "#set par(justify: false, leading: 0.45em)\n" ..
        "#text(font: " .. SANS .. ', size: 19pt, weight: "semibold", fill: ' .. BLUE .. ")[" ..
        inlines_to_typst(it.number) .. "]\\\n" ..
        "#text(font: " .. SANS .. ", size: 8.4pt, fill: " .. GREY .. ")[" .. inlines_to_typst(it.rest) .. "]]]"
    end
    return typst("#block(width: 100%, above: 1.4em, below: 1.6em, breakable: false)[\n#grid(columns: (" ..
      string.rep("1fr, ", #items) .. "), column-gutter: 1.1em,\n" .. table.concat(cells, ",\n") .. ")]")
  elseif quarto.doc.is_format("docx") then
    local row, aligns, widths = {}, {}, {}
    for _, it in ipairs(items) do
      row[#row + 1] = { pandoc.Para({ pandoc.Strong(it.number) }), pandoc.Para(it.rest) }
      aligns[#aligns + 1] = pandoc.AlignLeft
      widths[#widths + 1] = 1 / #items
    end
    local headers = {}
    for i = 1, #items do headers[i] = {} end
    return pandoc.utils.from_simple_table(pandoc.SimpleTable({}, aligns, widths, headers, { row }))
  end
end

function Div(el)
  if el.classes:includes("keypoints") then return keypoints(el) end
  if el.classes:includes("keygrid") then return keygrid(el) end
  if el.classes:includes("stats") then return stats(el) end
  return nil
end
