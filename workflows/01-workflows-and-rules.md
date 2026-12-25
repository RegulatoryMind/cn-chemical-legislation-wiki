---
title: China Chemical Legislation Wiki - workflows and rules
version: 1.0
last_updated: 2026-12-25
---

# China Chemical Legislation Wiki – Workflows and Rules

> The operating guide for building and maintaining this bilingual wiki with an AI assistant. Give this file (or [AGENTS.md](../AGENTS.md), its short version) to your assistant before any change. It works with any assistant that can read and write files (Claude Code, GitHub Copilot, Cursor, Codex …).

**Roles** – **Maintainer**: the human expert who chooses sources, asks questions and takes decisions. **Assistant**: the AI that writes and maintains the wiki pages.

## 1. Purpose
A compounding knowledge base on the **chemical legislation of mainland China** for chemical formulators, suppliers and regulatory experts, in English and Simplified Chinese. Two layers:
- **Core horizontal legislation** (10 texts): Ecological Environment Code; Environmental Protection Law and Solid Waste Law (both repealed by the Code); New Chemical Substances Registration Measures (2026, and the earlier MEE Order No. 12 and 2003 Provisions); hazardous chemicals; precursor chemicals; ozone-depleting substances; first import and toxic chemicals trade.
- **Industry legislation** (2 texts): pesticides; cosmetics. Three industries are analysed: detergents and cleaning products (no sector act, core rules only), cosmetics and personal care, agrochemicals and pesticides.

Based on Andrej Karpathy's **[LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)**. **Research aid, not legal advice.** Hong Kong, Macao and Taiwan are out of scope.

## 2. Three layers
1. **`legal-texts/`** – immutable. New texts are added as new files; existing ones are never edited.
2. **`wiki/en/` and `wiki/zh/`** – written by the assistant; the maintainer reads, asks and decides.
3. **`AGENTS.md`, `workflows/`, `tools/`** – schema, rules and checks.

## 3. Structure (the same folders in both languages)
```
wiki/en/                                   wiki/zh/
├── index · overview · log ·               ├── 索引 · 概述 · 更新日志 ·
│   open-questions                         │   待解决问题   (same numbers in both)
├── sources/        one summary per legal text ("<X> - summary" / "<X> - 原文摘要")
├── legislation/    one page per act (Core horizontal, Industries)
├── concepts/       cross-cutting topics + "Acronyms and glossary" / "缩略语和术语表"
├── entities/       ministries and other bodies
└── analyses/       Core horizontal legislation/ · Industries/<Industry>/ (three pages each)
```
**Each industry folder has three pages:** *start here* (major requirements at a glance, reading order, question-to-page table), *alignment with core horizontal legislation* (alignment map and interpretation insights) and *deadlines and action checklist* (timeline; Now / Next 12 months / Later).

**Relationship codes:** Builds on · Lex specialis · Excluded from core law · Stricter than core law · Parallel · Trigger.

## 4. Page rules
- **Registry first:** every page has one row in `tools/registry.json` with its English and Chinese name and folder. Add the row before writing the page.
- **Links:** `[[Page Name]]` only; English pages link to English names, Chinese pages to Chinese names. In a table cell escape the alias pipe: `[[Page\|text]]`. Never put `[` or `]` inside a link target.
- **Citations:** every factual claim, by article: `Art. 5(2)(iii)` = 第5条第2款第（三）项. For the Code cite the article and optionally the PDF page.
- **Terms:** follow `tools/TERMS.md`. Chinese pages use the statutory term of the legal text; English pages use the official English term and give the Chinese at first use, e.g. "highly toxic chemicals (剧毒化学品)". Unofficial translations are marked as such.
- **Parity:** write the English page first, then the Chinese page with the same headings, table rows, citations and links. Never add a fact to one language only.
- **English-only sources:** their Chinese pages say that the Chinese original is not in the legal texts.
- **Status:** in force | repealed | superseded | partly in force | validity unclear | n/a. A repealed act keeps its page, with a mapping to the act that replaced it.
- **Analysis pages** open with the takeaways box (3–5 bullets, grounded in the page).
- **Accuracy:** never rely on the assistant's memory. Interpretations and calculated dates are marked; gaps go to the open questions. Missing catalogues and GB standards are named as missing, not guessed.
- **Privacy:** no personal data, no internal company information, no feedback or contact boxes.

## 5. Adding a legal text
1. Take the text from an official site (npc.gov.cn, gov.cn, mee.gov.cn or the competent ministry).
2. Convert it to Markdown; keep article numbers, tables and annexes. Put the title, `**Source URL:**` and `**Source title:**` at the top.
3. Save it as `<English short name> (raw text).md` in `legal-texts/core-horizontal/` or `legal-texts/industries/`.
4. Check what the file really contains: which revision, complete to the last article, annexes present. File names can be wrong; the text decides.

## 6. Ingest
1. Read both the index and the open questions.
2. Write the source summary, then create or update the legislation, concept, entity and analysis pages, in both languages.
3. Update the navigation pages: start pages, decision-making overview, alignment matrix, deadline checklists, China and EU comparison.
4. Update the hubs in both languages: index, overview, log, open questions, glossary.
5. Run `python tools/check_wiki.py` and fix everything it reports.

**Large ingests** can use several AI writers in parallel: give each the [writer brief](02-writer-brief-template.md) and its own list of pages, then one integration pass for the navigation pages and hubs.

## 7. Query
Read the index, then the relevant pages; open the legal text for detail. Answer with citations. Offer to save valuable answers as an analysis page in both languages.

## 8. Lint
On request: contradictions, superseded claims, dates that have passed, texts that may have been revised, orphan pages, EN/ZH differences. Fix, log and run the checker.

## 9. Log and versions
The logs are append-only: `## [YYYY-MM-DD] <ingest | lint | analysis | structure> | <title>`. Raise the version of this file after every change to the rules, and commit after every ingest.
