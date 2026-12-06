# File Me to the Moon · Forensics · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{pptx}`

## Challenge

> Frank sinatra accidentally deleted the file extension on one of his files!!!
> What file extension is it supposed to be?
> `boroCTF{file_extension}`

A single file, `superfile` (351.4 KB), is provided with no extension. No remote service.

## Recon

Running `file superfile` immediately returns:

```
superfile: Microsoft PowerPoint 2007+
```

The magic bytes at the start are `PK\x03\x04` — the ZIP local-file header. This is the tell-tale signature shared by all OOXML formats (`.docx`, `.xlsx`, `.pptx`, `.potx`, `.ppsx`, …). The `file` utility has already narrowed it to "PowerPoint 2007+", but we need the exact extension.

Unzip reveals the internal structure:

```
[Content_Types].xml
_rels/
docProps/app.xml
docProps/core.xml
ppt/
ppt/presentation.xml
ppt/slides/slide1.xml
ppt/slideMasters/
ppt/slideLayouts/
ppt/theme/
```

The presence of a `ppt/` tree (rather than `word/` or `xl/`) confirms this is a PowerPoint package, not Word or Excel. Two artefacts pin the exact sub-type:

1. **`[Content_Types].xml`** — the master MIME registry for all parts. The main override entry reads:

   ```xml
   <Override PartName="/ppt/presentation.xml"
             ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
   ```

   The MIME type suffix `.presentation.main+xml` (as opposed to `.template.main+xml` for `.potx` or `.slideshow.main+xml` for `.ppsx`) unambiguously identifies a standard editable presentation — i.e., `.pptx`.

2. **`docProps/app.xml`** — records `<Application>Microsoft Office PowerPoint</Application>`.

3. **Slide content** — `ppt/slides/slide1.xml` contains the text "What file type is this? By yours truly ~ ForeverFlames", confirming the file is intentionally the challenge artefact.

## Vulnerability / key insight

**File-type identification via magic bytes and OOXML content inspection.**

Every modern Office Open XML format is a ZIP archive, so the magic bytes alone only tell you "it's a ZIP." The real discriminator lives *inside* the archive:

- The `ppt/` vs `word/` vs `xl/` top-level directory names.
- The `ContentType` attribute in `[Content_Types].xml`, which maps each part to its OOXML MIME type. The MIME type encodes the exact format class (`.presentationml.presentation` vs `.presentationml.template` vs `.presentationml.slideshow`).

General technique: when `file` gives a broad answer (or when you have an unknown binary blob), always inspect magic bytes first, then — for container formats (ZIP, OLE, ISO, etc.) — look inside the container for format-specific metadata.

## Exploitation

The solve requires no scripting — pure forensic triage:

```bash
# 1. Identify the container format
file superfile
# → superfile: Microsoft PowerPoint 2007+

# 2. Unzip and inspect the content-type manifest
unzip -p superfile '[Content_Types].xml'
# Look for the Override entry for /ppt/presentation.xml
# ContentType="...presentationml.presentation.main+xml"  → .pptx

# 3. Cross-check with app metadata
unzip -p superfile docProps/app.xml
# → <Application>Microsoft Office PowerPoint</Application>
```

The `file` command alone was sufficient to know it is "Microsoft PowerPoint 2007+"; the OOXML inspection confirmed the exact variant is `.pptx` (not `.potx` template or `.ppsx` show).

Flag format wraps the bare extension: `boroCTF{pptx}`.

## Flag & lesson

```
boroCTF{pptx}
```

**Lesson:** OOXML formats (Office 2007+) are ZIP archives with magic bytes `PK\x03\x04`. Never stop at the ZIP detection — `[Content_Types].xml` inside the archive holds the definitive per-part MIME type that resolves the exact Office format and sub-type. `file(1)` handles the common cases automatically, but understanding the OOXML structure lets you triage even when tooling is ambiguous or the format is obscure.
