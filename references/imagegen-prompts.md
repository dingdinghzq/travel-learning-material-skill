# Imagegen Prompt Reference

Use one imagegen call per full page. Keep prompts compact, exact, and page-specific. Render all visible text directly inside the magazine page in the language selected by the user.

## Shared Prompt Skeleton

```text
Use case: scientific-educational
Asset type: full A4 portrait printable <LANGUAGE> magazine page, page <N> <purpose>
Primary request: Create a polished magazine-style study-trip preview page about <PLACE>.
Text (verbatim, exact <LANGUAGE>, render directly in the image): <all visible text for this page>
Scene/backdrop: <place-specific visual scene, map, people, artifacts, landscape>
Style/medium: high-end geography/culture/travel magazine, elegant editorial layout, crisp <LANGUAGE> typography, print-ready.
Composition/framing: A4 portrait, safe margins, clear hierarchy, integrated title, captions, labels, and cards, <page-specific layout>.
Color palette: ivory paper, place-appropriate accent colors, ink black, subtle gold/teal/earth tones.
Constraints: include the quoted <LANGUAGE> text directly in the image; all text must be exactly as quoted; no extra fake text; avoid watermark, logo, QR code, and fake signage unless the page purpose explicitly requires them; high readability for printing.
```

## Prompt Notes

- Keep text short enough for imagegen. Move dense explanations to appendix pages.
- Do not ask for "no text", "blank text areas", or text-free backgrounds by default. Use those constraints only when the user explicitly wants manual/local typesetting after image generation.
- If a generated page has mostly correct, readable text in the selected language, preserve it as a unified image. Use local overlays only for critical corrections, unreadable text, or factual mistakes.
- Do not mix Chinese and English interface text unless the page plan explicitly calls for bilingual labels. Original-language literary titles or inscriptions may be retained with a concise translation.
- Ask for "schematic map" when geographic accuracy is approximate.
- For academic pages, include paper titles but avoid fake DOI strings unless verified separately.
- Use "no fake book covers" for literature pages.
- When imagegen creates a beautiful page with a minor page-number artifact, prefer keeping it unless the artifact confuses the reader.

## Suggested Per-Page Text Density

- Cover: 3-5 text items.
- Overview: headline, subhead, 4 cards, 1 observation prompt.
- Map/geography: headline, subhead, 5-8 labels, 3 cards.
- Mechanism: headline, subhead, 3-6 labels, 3 cards, 1 quote.
- History: headline, subhead, 5 timeline points, 1 quote.
- People: headline, subhead, 4 profile cards, 1 discussion prompt.
- Literature: headline, subhead, 4 reading cards, 1 writing task.
- Papers: headline, subhead, 4 cards, 1 keyword box, 1 question.
- Impact: headline, subhead, 4 cards, 1 quote, 2-3 questions.
- Field handbook: checklist, note prompts, glossary.
