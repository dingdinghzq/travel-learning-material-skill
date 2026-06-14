---
name: travel-learning-material-skill
description: Create polished Chinese or English travel-learning and study-trip preview materials as printable PDF booklets for a place or heritage site. Use when Codex is asked to make a magazine-like 游学预习材料, 研学预习材料, travel-learning guide, or field-study booklet with an introduction, historical background, map and geography, literature, notable figures, modern impact, academic sources, AI-generated pages, and a readable appendix with substantial literary excerpts or related chapters.
---

# Travel Learning Material Skill

## Overview

Use this skill to produce a print-ready Chinese or English travel-learning PDF for a user-specified place. Treat the place name and output language as variables; keep the overall deliverable pattern: roughly 10 visually rich front pages plus optional long-form appendix pages.

Use the `imagegen` skill for full-page raster magazine pages and the `pdf` skill for assembly, text appendix pages, and render verification.

## Default Deliverable Shape

1. First 10 pages: full A4 portrait imagegen pages, magazine style, suitable for direct printing.
2. Appendix pages: deterministic PDF text layout for long readings, literary original excerpts or related chapters, paper references, citations, notes, and worksheets.
3. Final output: one PDF saved in the task output directory, with rendered PNG contact sheets checked before delivery.

Default first 10 pages:

1. Cover
2. Basic overview
3. Map and geography
4. Core mechanism or spatial logic
5. Historical timeline/background
6. Notable people
7. Literature and reading
8. Science, technology, or cultural achievements
9. Evaluation and contemporary impact
10. Field handbook/worksheet

Read `references/page-plan.md` when adapting the outline to a new site. Read `references/imagegen-prompts.md` before generating the first 10 pages.
Read `references/source-and-copyright.md` before adding long excerpts, modern literary works, or paper/source lists.

## Workflow

1. Determine the output language before research or generation. If the user has not explicitly selected a language, ask one short question: "Should the material be in Chinese or English?" Do not infer the choice only from the language of the request. Once selected, keep headings, visible page text, appendix prose, worksheets, captions, and explanatory notes consistently in that language. Preserve titles and quotations in their original language when academically useful, with a translation or gloss in the selected language.
2. Clarify further only if the place is ambiguous or the audience/grade level materially changes the booklet. Otherwise proceed.
3. Research the place using current, reliable sources. Prefer official heritage/tourism/culture sources, encyclopedia sources, primary texts, and scholarly metadata or papers. Browse when facts, access dates, current status, policies, figures, or recommendations may have changed.
4. Build a source brief with:
   - basic introduction
   - location and geographic context
   - historical background
   - notable people
   - literature or cultural works, including public-domain original texts, related chapters/sections, inscriptions, myths, oral traditions, and modern copyrighted works that need reading guides instead of reproduction
   - contemporary impact/evaluation
   - science, technology, or cultural achievements
5. Generate 10 full-page A4 portrait imagegen pages. Ask imagegen for complete page layout with the visible text rendered directly in the selected language, but expect minor OCR-like artifacts. Do not default to text-free backgrounds plus local text overlays; use local PDF text overlays only for serious factual/text defects or when the generated text is unreadable.
6. Create appendix pages with deterministic PDF text layout in the selected language. Include a dedicated literary reader section by default, not only bibliography: choose relevant public-domain/classical poems, essays, inscriptions, myths, travel writing, or coherent chapter/section excerpts when available. For modern copyrighted works, do not include full articles/chapters even if copies appear online; provide summaries, short compliant excerpts, reading guides, and links/citations.
7. Assemble the PDF. Use `scripts/assemble_pdf.py` if the front pages are already images and the appendix is already a PDF.
8. Render-check the final PDF pages or at least a contact sheet plus selected high-resolution pages. Iterate until there are no obvious layout defects, clipping, unreadable text, or unwanted overlays.
9. Report the final PDF path, page count, selected language, and any limitations, especially copyright decisions or sources that could not be verified.

## Imagegen Rules

- Generate the first 10 pages as whole pages, not separate illustrations, when the user values beauty over text extraction.
- Use A4 portrait framing, safe print margins, exact page purpose, and exact strings in the selected language that imagegen should render directly on the page.
- Keep per-page text concise. Dense body text belongs in deterministic appendix pages.
- Do not ask for "no text", "blank text areas", or text-free backgrounds unless the user explicitly wants later manual typesetting or the page is meant to be a pure illustration.
- Avoid fake extra text, watermarks, logos, QR codes, and fake signage, but do not let these avoidance constraints remove the requested page title, labels, captions, or body text.
- Use local PDF text overlays only for critical corrections. If a correction harms visual quality more than the original artifact, keep the original image.
- Copy final generated image assets from Codex's generated image directory into the workspace; never reference project assets only from the global generated image location.

## Appendix Rules

- Include enough original material for real reading by default, but separate long readings from the first 10 magazine pages.
- Include a substantial literary reader appendix whenever the place has relevant literature: aim for 2-5 public-domain/classical items or coherent related chapters/sections, each with a source label, short context note, and reading prompts.
- Prefer complete short poems, inscriptions, myths, or self-contained public-domain passages over tiny decorative quotations. For longer public-domain works, choose coherent excerpts or chapters that connect to the place, route, landscape type, historical period, or cultural theme.
- If a work is thematically useful but not directly about the place, label it as comparative reading rather than implying direct historical evidence.
- For copyrighted modern works, follow copyright limits: no full articles, chapters, lyrics, or long substitute passages. Use short excerpts, paraphrase, reading structure, discussion questions, and links to authorized editions.
- Include academic papers with title, year, author if available, DOI/link, and a one-sentence reason to read.

## PDF Assembly

Use `scripts/assemble_pdf.py` when useful:

```powershell
python C:\Users\dingd\.codex\skills\travel-learning-material-skill\scripts\assemble_pdf.py `
  --front-dir work\assets\imagegen_pages `
  --appendix-pdf work\appendix.pdf `
  --out outputs\place-study-preview.pdf
```

The script expects image files named in sortable page order, such as `page-01.png` through `page-10.png`. It converts them to high-quality JPEG internally so the PDF stays shareable.

## Validation Checklist

- First 10 pages are visually rich imagegen pages.
- The output language was explicitly selected by the user and is consistent across visual pages and appendices.
- Place-specific facts are sourced and not carried over from an earlier location.
- Map/geography page reflects the new place, not the template location.
- Literature page includes works genuinely related to the place.
- Appendix includes a substantive literary reader with public-domain original text or related chapters/sections where available.
- Modern copyrighted works are not reproduced in full.
- Final PDF renders correctly and is a practical file size.
- Final answer links only to user-facing deliverables in the appropriate output folder.
