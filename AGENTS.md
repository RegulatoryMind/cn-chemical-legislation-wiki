# AGENTS.md – schema of the China Chemical Legislation Wiki

Instructions for AI assistants working in this repository. The repository follows Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern: immutable raw sources, an LLM-maintained wiki and this schema file. It is the Chinese sister of the EU, US and UK Chemical Legislation Wikis. The full operating guide is [`workflows/01-workflows-and-rules.md`](workflows/01-workflows-and-rules.md); keep this file consistent with it.

## Layers
1. `legal-texts/` – **immutable** Markdown conversions of 12 legal texts of mainland China, in `core-horizontal/` (10) and `industries/` (2). Never edit, rename, move or delete. In wiki pages these files are called the "raw data" or "raw texts".
2. `wiki/en/` and `wiki/zh/` – assistant-written pages. **Every page exists twice**, in English and in Simplified Chinese, in the same (English) folder names: `sources/`, `legislation/{Core horizontal, Industries}/`, `concepts/`, `entities/`, `analyses/{Core horizontal legislation, Industries/<Industry>}/`. Hubs: `index`, `overview`, `log`, `open-questions` / `索引`, `概述`, `更新日志`, `待解决问题`.
3. `tools/` – `registry.json` (every page with its English and Chinese name), `TERMS.md` (statutory terms in both languages), `check_wiki.py` (quality checks). There is no HTML edition.

## Answering questions
- Read `wiki/en/index.md` (or `wiki/zh/索引.md`) first, then the relevant pages; open the legal text for detail.
- **Never answer from memory.** Cite wiki pages and the article. Say clearly when the wiki does not cover something: many catalogues, GB standards and local rules are not in the legal texts.
- The wiki is a research aid, not legal advice; only the official Chinese text is authoritative.

## Conventions when writing
- Obsidian wikilinks `[[Page Name]]` only, no folder prefixes. English pages link to English names, Chinese pages to Chinese names. Legal texts are linked as `[[X (raw text)]]`, in Chinese pages `[[X (raw text)|原文]]`.
- Frontmatter on every page: type, title, lang, counterpart, status, jurisdiction (`China (mainland)`), reference, effective_date, last_verified, sources, tags.
- Every factual claim cites an article: `(Source: [[X - summary]], Art. 5(2)(iii))` / `（来源：[[X - 原文摘要]]，第5条第2款第（三）项）`.
- **Parity:** the Chinese page has the same sections, tables, rows, citations and links as the English page.
- **Terms:** English pages use official English titles and terms, Chinese pages the exact statutory terms of the legal texts (`tools/TERMS.md`).
- Analysis pages open with a **Key takeaways** / **要点** box. Each industry has three pages: start here, alignment with core horizontal legislation (codes Builds on / Lex specialis / Excluded / Stricter / Parallel / Trigger), deadlines and action checklist.
- Uncertain, inferred or calculated points are marked "(interpretation)" or "(calculated)" and go to `open-questions.md` and `待解决问题.md` under the same number. Contradictions are flagged, never silently overwritten.
- No personal or confidential data. No feedback or contact boxes.
- After any change: append to both logs, update both indexes and run `python tools/check_wiki.py`.

## Workflows
Ingest, query, lint and parallel agents: [`workflows/01-workflows-and-rules.md`](workflows/01-workflows-and-rules.md). Writer brief: [`workflows/02-writer-brief-template.md`](workflows/02-writer-brief-template.md). Ready-made prompts: [`workflows/03-prompt-library.md`](workflows/03-prompt-library.md).
