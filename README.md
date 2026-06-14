# Travel Learning Material Skill

A Codex skill for creating polished Chinese or English travel-learning and
study-trip preview booklets (`游学预习材料` / `研学预习材料`) as print-ready PDFs.

The workflow combines:

- an explicit Chinese-or-English language choice before generation
- 10 image-generated A4 magazine pages with visible text in that language
- researched geographic, historical, cultural, and scientific context
- substantial public-domain literary readings and related chapters
- academic and official source lists
- field observation worksheets
- deterministic PDF assembly and visual QA

## Repository Structure

```text
.
|-- SKILL.md
|-- agents/
|   `-- openai.yaml
|-- references/
|   |-- imagegen-prompts.md
|   |-- page-plan.md
|   `-- source-and-copyright.md
`-- scripts/
    `-- assemble_pdf.py
```

## Install

Clone the repository into your Codex skills directory:

```powershell
git clone https://github.com/dingdinghzq/travel-learning-material-skill.git `
  "$HOME/.codex/skills/travel-learning-material-skill"
```

Install the PDF assembly dependencies:

```powershell
python -m pip install -r requirements.txt
```

Restart Codex after installation so the skill is discovered.

## Use

Example prompts:

```text
使用 travel-learning-material-skill 制作九寨沟游学预习材料。
```

```text
制作昆明的游学预习材料，重点讲一下斗南花市。
```

If the prompt does not explicitly request Chinese or English, the skill asks
which language to use before it researches or generates the booklet.

```text
Use travel-learning-material-skill to create an English field-study preview
booklet about Yellowstone National Park.
```

The skill expects access to image generation, web research, and local PDF
rendering tools. Generated page images should be copied into the workspace
before final PDF assembly.

## Assemble a PDF

When the visual pages and appendix PDF are ready:

```powershell
python scripts/assemble_pdf.py `
  --front-dir work/assets/imagegen_pages `
  --appendix-pdf work/appendix.pdf `
  --out outputs/place-study-preview.pdf
```

Front-page images should use sortable names such as `page-01.png` through
`page-10.png`.

## Copyright

The skill separates public-domain literary texts from modern copyrighted
works. Modern articles, books, documentaries, and papers should be summarized
or cited rather than reproduced in full.

## License

MIT
