-- Pandoc Lua filter: custom book structures for Typst (print) and EPUB (ebook).
--   # Title {.part number="I"}          -> part page
--   # Title {.unnumbered}                -> unnumbered chapter-level heading
--   ::: {.box title="..." kind="note|action|local"} ... :::   -> callout box
--   ::: lead ... :::                     -> chapter lead paragraph
-- For Indonesian Typst output, soft hyphens are inserted following Indonesian
-- syllabification rules (Typst ships no Indonesian hyphenation patterns).

local fmt = FORMAT
local is_typst = fmt:match("typst") ~= nil
local lang = "en"
local cite_labels = {}

local doc_id = "doc"
local fig_no = 0
local table_no = 0

local function tesc(s)
  s = s:gsub("\\", "\\\\"):gsub('"', '\\"')
  return s
end

local function cesc(s) -- escape for typst content brackets
  return (s:gsub("([\\%[%]#%*_@<>`%$])", "\\%1"))
end

-- ---------------- Indonesian syllabification ----------------
local V = { a = true, e = true, i = true, o = true, u = true }
local DIGRAPH = { ng = true, ny = true, kh = true, sy = true }

local function units(w)
  local u, i = {}, 1
  while i <= #w do
    local two = w:sub(i, i + 1)
    if DIGRAPH[two] then
      table.insert(u, two); i = i + 2
    else
      table.insert(u, w:sub(i, i)); i = i + 1
    end
  end
  return u
end

local function syllabify(word)
  if #word < 7 or word:match("[^a-z]") then return nil end
  local u = units(word)
  local isv = {}
  for k, x in ipairs(u) do isv[k] = V[x] or false end
  local breaks = {}
  local k = 1
  -- find vowel positions
  local vpos = {}
  for j = 1, #u do if isv[j] then table.insert(vpos, j) end end
  for n = 1, #vpos - 1 do
    local a, b = vpos[n], vpos[n + 1]
    local nc = b - a - 1
    if nc == 1 then breaks[a] = true          -- V-CV
    elseif nc == 2 then breaks[a + 1] = true  -- VC-CV
    elseif nc >= 3 then breaks[a + 1] = true  -- VC-CCV
    end -- nc == 0 (VV): no break
  end
  local out, len = {}, 0
  local total = #word
  for j = 1, #u do
    table.insert(out, u[j]); len = len + #u[j]
    if breaks[j] and len >= 3 and (total - len) >= 3 then table.insert(out, "\u{00AD}") end
  end
  return table.concat(out)
end

local function hyph_id(s)
  return (s:gsub("(%a+)", function(w)
    if w:match("^%l+$") then return syllabify(w) or w end
    return w
  end))
end

-- ---------------- filters ----------------
function Meta(m)
  if m.lang then lang = pandoc.utils.stringify(m.lang) end
  if m["doc-id"] then doc_id = pandoc.utils.stringify(m["doc-id"]) end
  -- Label (Penulis, tahun) untuk gaya rujukan dalam paragraf, dibaca dari
  -- berkas JSON yang ditulis build.py dari reference/bibliografi.csv.
  if m["cite-labels"] then
    local path = pandoc.utils.stringify(m["cite-labels"])
    local fh = io.open(path, "r")
    if fh then
      local raw = fh:read("a")
      fh:close()
      cite_labels = pandoc.json.decode(raw) or {}
    end
  end
  return m
end

local function Header(h)
  if h.level ~= 1 then return nil end
  local title = pandoc.utils.stringify(h.content)
  if h.classes:includes("part") then
    if is_typst then
      local num = h.attributes["number"] or ""
      return pandoc.RawBlock("typst", string.format('#part-page(number: "%s", title: "%s", lang: "%s")', tesc(num), tesc(title), lang))
    else
      local num = h.attributes["number"] or ""
      local label = (lang == "id") and "Bagian " or "Part "
      h.content = { pandoc.Str(label .. num .. ": " .. title) }
      h.classes:insert("unnumbered")
      return h
    end
  end
  if is_typst and h.classes:includes("unnumbered") then
    local outlined = h.classes:includes("unlisted") and "false" or "true"
    return pandoc.RawBlock("typst", string.format('#heading(level: 1, numbering: none, outlined: %s)[%s]', outlined, cesc(title)))
  end
  return nil
end

local cited = {}

local function Cite(c)
  -- Gaya rujukan dalam paragraf: (Penulis, tahun), seperti Surviving the Future,
  -- bukan nomor yang menunjuk ke daftar pustaka.
  local labels, keys_src = {}, {}
  for _, k in ipairs(c.citations) do
    local key = k.id:gsub("^@", "")
    keys_src[#keys_src + 1] = key
    labels[#labels + 1] = cite_labels[key] or key
  end
  if is_typst then
    -- #cite-key menandai kunci asli untuk build.py (tidak tercetak);
    -- #cite-ref mencetak label (Penulis, tahun).
    return { pandoc.RawInline("typst", string.format('#cite-key("%s")#cite-ref("%s")',
      tesc(table.concat(keys_src, "; ")), tesc(table.concat(labels, "; ")))) }
  end
  return { pandoc.RawInline("html", string.format('<span class="citation">(%s)</span>',
    table.concat(labels, "; "))) }
end

local function Div(d)
  if d.classes:includes("box") then
    local title = d.attributes["title"] or ""
    local kind = d.attributes["kind"] or "note"
    if is_typst then
      local blocks = { pandoc.RawBlock("typst", string.format('#callout(title: "%s", kind: "%s")[', tesc(title), kind)) }
      for _, b in ipairs(d.content) do table.insert(blocks, b) end
      table.insert(blocks, pandoc.RawBlock("typst", "]"))
      return blocks
    else
      local c = { pandoc.Div({ pandoc.Para({ pandoc.Strong({ pandoc.Str(title) }) }) }, pandoc.Attr("", { "box-title" })) }
      for _, b in ipairs(d.content) do table.insert(c, b) end
      return pandoc.Div(c, pandoc.Attr("", { "box", "box-" .. kind }))
    end
  end
  if d.classes:includes("part") then
    local num = d.attributes["number"] or ""
    local ttl = d.attributes["title"] or ""
    if is_typst then
      local paras0 = {}
      for _, b in ipairs(d.content) do
        if b.t == "Para" then table.insert(paras0, pandoc.utils.stringify(b.content)) end
      end
      local blurb = paras0[1] or ""
      local blocks = { pandoc.RawBlock("typst", string.format('#part-page(number: "%s", title: "%s", blurb: "%s", lang: "%s")', tesc(num), tesc(ttl), cesc(blurb), lang)) }
      -- isi div = catatan bagian (satu paragraf); cetak kecil di bawah judul
      -- paragraf pertama = anak judul; sisanya = catatan
      local paras = {}
      for _, b in ipairs(d.content) do
        if b.t == "Para" then table.insert(paras, pandoc.utils.stringify(b.content)) end
      end
      for i = 2, #paras do
        table.insert(blocks, pandoc.RawBlock("typst",
          string.format('#v(20pt)\n#align(center, block(width: 68%%, align(center, text(size: 10pt, style: "italic", fill: muted, [%s]))))', cesc(paras[i]))))
      end
      return blocks
    else
      return nil
    end
  end

  if d.classes:includes("lead") then
    if is_typst then
      local blocks = { pandoc.RawBlock("typst", "#lead[") }
      for _, b in ipairs(d.content) do table.insert(blocks, b) end
      table.insert(blocks, pandoc.RawBlock("typst", "]"))
      return blocks
    end
  end
  if is_typst and (d.classes:includes("hanging") or d.classes:includes("plain")) then
    local rule = d.classes:includes("hanging")
      and "#set par(hanging-indent: 1.3em, first-line-indent: 0pt, justify: false, spacing: 0.95em)\n#set text(size: 9.4pt)"
      or "#set par(first-line-indent: 0pt, spacing: 0.85em)\n#set text(size: 9.6pt)"
    local blocks = { pandoc.RawBlock("typst", "#[\n" .. rule) }
    for _, b in ipairs(d.content) do table.insert(blocks, b) end
    table.insert(blocks, pandoc.RawBlock("typst", "]"))
    return blocks
  end
  if d.classes:includes("pagebreak") and is_typst then
    return pandoc.RawBlock("typst", "#pagebreak()")
  end
  return nil
end

local function Table(t)
  -- tabel selebar teks; lebar kolom dari panjang isi baris (bukan dari header,
  -- yang panjangnya menyesatkan), lalu diratakan dengan eksponen 0,8 supaya
  -- kolom "Sumber" tidak terhimpit sampai satu kata per baris
  local n = #t.colspecs
  local lens = {}
  for i = 1, n do lens[i] = 6 end
  local function scan(rows)
    for _, row in ipairs(rows) do
      for i, cell in ipairs(row.cells) do
        if i <= n then
          local l = #pandoc.utils.stringify(cell.contents)
          if l > lens[i] then lens[i] = l end
        end
      end
    end
  end
  for _, b in ipairs(t.bodies) do scan(b.body) end
  local total = 0
  for i = 1, n do
    lens[i] = math.min(math.max(lens[i], 14), 46) ^ 0.8
    total = total + lens[i]
  end
  -- kolom sumber pada tabel indikator (4 kolom): label seperti "BC Coroners
  -- Service 2022" butuh ruang lebih dari panjang isinya sendiri
  if n == 4 then
    local h = pandoc.utils.stringify(t.head.rows[1].cells[n].contents)
    if h == "Source" or h == "Sumber" then
      total = total - lens[n]
      lens[n] = lens[n] * 1.18
      total = total + lens[n]
    end
  end
  for i = 1, n do
    local al = t.colspecs[i][1]
    if al == "AlignDefault" or al == pandoc.AlignDefault then al = pandoc.AlignLeft end
    t.colspecs[i] = { al, lens[i] / total }
  end
  -- Penanda <tab-berkas-N> untuk Daftar Tabel. Nomor halaman dihitung Typst;
  -- urutan dan caption dikumpulkan build.py dari berkas .typ.
  table_no = (table_no or 0) + 1
  t.attr = t.attr or pandoc.Attr()
  t.attr.identifier = "tab-" .. doc_id .. "-" .. table_no
  return t
end

-- Gambar: beri penanda <fig-berkas-N> untuk Daftar Gambar.
local function Image(img)
  fig_no = fig_no + 1
  img.attr = img.attr or pandoc.Attr()
  img.attr.identifier = "fig-" .. doc_id .. "-" .. fig_no
  return img
end

local function Str(s)
  -- Hyphenation diserahkan ke Typst (pola bahasa + kamus kata).
  -- Fungsi hyph_id sempat menandai semua kata dengan soft hyphen, tetapi
  -- pada kata seperti "kebijakan" ia memotong di tengah klaster ("kebi-d-d").
  return nil
end

local function Code() return nil end

return {
  { Meta = Meta },
  { Header = Header, Div = Div, Table = Table, Cite = Cite },
  { Str = Str, Code = Code, Image = Image, Link = function(l) return l end }
}
