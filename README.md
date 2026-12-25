<div align="center">

# 🧪 China Chemical Legislation Wiki

**12 chemical legal texts of mainland China in clean Markdown + a 176-page bilingual (English / 简体中文), fully cited wiki that explains how they fit together.**

*中国化学品法规知识库 – 每个页面均有英文版和简体中文版。*

Built for regulatory affairs experts, product stewards, formulators and anyone building **AI tools on Chinese chemical law**.

[![Live website](https://img.shields.io/badge/🌐_Live_website-legislationwiki.com/ch-0a66c2?style=for-the-badge)](https://legislationwiki.com/ch/chemicals/)

![Legal texts](https://img.shields.io/badge/legal_texts-12-2e7d32)
![Wiki pages](https://img.shields.io/badge/wiki_pages-88_EN_%2B_88_ZH-6a1b9a)
![Industries](https://img.shields.io/badge/industries-3-ef6c00)
![Languages](https://img.shields.io/badge/languages-English_%7C_中文-00838f)
![Broken links](https://img.shields.io/badge/broken_links-0-brightgreen)
![Format](https://img.shields.io/badge/format-Markdown_%7C_Obsidian-black)

[**English start**](wiki/en/index.md) · [**中文入口**](wiki/zh/%E7%B4%A2%E5%BC%95.md) · [**Get the legal texts**](#1-download-the-legal-texts-for-your-ai-project) · [**Build your own**](#3-build-and-grow-your-own-wiki-with-ai) · [**See it live**](https://legislationwiki.com/ch/chemicals/)

**Other editions:** [EU](https://github.com/RegulatoryMind/eu-chemical-legislation-wiki) · [US](https://github.com/RegulatoryMind/us-chemical-legislation-wiki) · [UK](https://github.com/RegulatoryMind/uk-chemical-legislation-wiki)

</div>

---

## Why this exists

Chinese chemical law changed a lot in 2026. The **Ecological Environment Code** (生态环境法典) entered into force on 15 August 2026 and repealed ten environmental laws, and new **New Chemical Substances Registration Measures** replaced MEE Order No. 12 on 24 October 2026. Hazardous chemicals, precursors, ozone-depleting substances, pesticides and cosmetics each keep their own regulation and authority. Most of these texts exist only in Chinese.

This repository gives you three things, free to reuse:

| | What you get | Who it is for |
|---|---|---|
| 📄 | **[`legal-texts/`](legal-texts/)** – 12 legal texts in Markdown (≈1 MB): 10 Chinese originals and 2 official English translations of older rules | Anyone building RAG, chatbots, agents or search over Chinese chemical law |
| 🧠 | **[`wiki/en/`](wiki/en/index.md)** and **[`wiki/zh/`](wiki/zh/%E7%B4%A2%E5%BC%95.md)** – 88 interlinked pages in each language: a summary and a legislation page for every text, 25 concepts, 12 authorities, 23 analyses across 3 industries, with claims cited to the article | Regulatory experts who want the analysis, in English or Chinese |
| ⚙️ | **[`workflows/`](workflows/) + [`tools/`](tools/)** – the method used to build and maintain the bilingual wiki, ready to copy, with a [list of statutory terms](tools/TERMS.md) in both languages | Experts who want to build the same thing for their own sector or country |

🌐 **See it online at [legislationwiki.com/ch](https://legislationwiki.com/ch/chemicals/)** – the same knowledge base as a searchable website with a language switch.

---

## What's covered

### Core horizontal legislation (applies to every sector)

| Topic | Legal text | Status |
|---|---|---|
| Environment, waste, permits, chemical risk control | Ecological Environment Code (生态环境法典) | in force since 2026-08-15 |
| New chemical substances | Registration Measures 2026 (新化学物质环境管理登记办法) | in force since 2026-10-24 |
| | MEE Order No. 12 (2020) · Provisions of 2003 | repealed / superseded, kept for comparison |
| Hazardous chemicals | State Council Order No. 591 (危险化学品安全管理条例), 2011 text | check later amendments |
| Precursor chemicals | State Council Order No. 445 (易制毒化学品管理条例) | in force |
| Ozone-depleting substances | State Council Order No. 573, 2026 text (消耗臭氧层物质管理条例) | in force |
| Toxic chemicals trade | First Import and Toxic Chemicals Provisions (1994) | validity unclear |
| Former laws | Environmental Protection Law (2014) · Solid Waste Law (2020) | repealed by the Code, with article mapping |

### 3 industries

Each industry has three ready-to-use analysis pages: **start here** (major requirements at a glance), **alignment with core horizontal legislation** and **deadlines and action checklist**.

| Industry | Sector law |
|---|---|
| [Detergents and cleaning products](wiki/en/analyses/Industries/Detergents%20and%20cleaning%20products/Detergents%20and%20cleaning%20products%20-%20start%20here.md) | none in the legal texts; the core rules apply |
| [Cosmetics and personal care](wiki/en/analyses/Industries/Cosmetics%20and%20personal%20care/Cosmetics%20and%20personal%20care%20-%20start%20here.md) | Regulation on the Supervision and Administration of Cosmetics (State Council Order No. 727) |
| [Agrochemicals and pesticides](wiki/en/analyses/Industries/Agrochemicals%20and%20pesticides/Agrochemicals%20and%20pesticides%20-%20start%20here.md) | Regulation on Pesticide Administration (State Council Order No. 216, 2022 revision) |

The full list with official sources is in **[legal-texts/README.md](legal-texts/README.md)**.

---

## 1. Download the legal texts for your AI project

The fastest way: **Code → Download ZIP** at the top of this page, then take the `legal-texts/` folder. Or with Git:

```bash
git clone https://github.com/RegulatoryMind/cn-chemical-legislation-wiki.git
```

Every file starts with its official source link. Split the Chinese texts by article (`第…条`), so your AI can cite the **article**:

```python
import pathlib, re

for f in pathlib.Path("legal-texts").rglob("*(raw text).md"):
    text = f.read_text(encoding="utf-8")
    # split at the start of each article: 第一条, 第二条 ... or Article 1, Article 2 ...
    for article in re.split(r"\n(?=[^\w\n]*(?:第[一二三四五六七八九十百千零〇]+条(?![的规第、和至])|Article \d+))", text):
        doc = {"source": f.stem, "text": article}
        # -> embed `doc` into your vector store
```

Note: the Ecological Environment Code comes from a PDF text layer with one fragment per line, so this simple split misses a few of its 1,242 articles. Join the lines first if you need every article.

Tip: the wiki's **source summaries** (`wiki/en/sources/`, `wiki/zh/sources/`) make excellent high-level chunks to retrieve first, before the full legal text.

## 2. Use the wiki and its analyses

**Option A – Read on GitHub.** Start at [`wiki/en/index.md`](wiki/en/index.md), [`wiki/zh/索引.md`](wiki/zh/%E7%B4%A2%E5%BC%95.md) or one of these:

- 🧭 [Core horizontal legislation – start here](wiki/en/analyses/Core%20horizontal%20legislation/Core%20horizontal%20legislation%20-%20start%20here.md)
- 🏛️ [Ecological Environment Code – what it consolidates and what changed on 2026-08-15](wiki/en/analyses/Core%20horizontal%20legislation/Ecological%20Environment%20Code%20-%20what%20it%20consolidates%20and%20what%20changed%20on%202026-08-15.md)
- 🆕 [New chemical substance registration – what changed from Order No. 12](wiki/en/analyses/Core%20horizontal%20legislation/New%20chemical%20substance%20registration%20in%20China%20-%20MEE%20Order%2040%20and%20what%20changed%20from%20Order%2012.md)
- ⚠️ [Hazardous chemicals – catalogue, permits, registration, SDS and transport](wiki/en/analyses/Core%20horizontal%20legislation/Hazardous%20chemicals%20safety%20management%20-%20catalogue%2C%20permits%2C%20registration%2C%20SDS%20and%20transport.md)
- 🇪🇺 [China and EU comparison](wiki/en/analyses/Core%20horizontal%20legislation/China%20and%20EU%20comparison%20-%20how%20Chinese%20chemical%20law%20maps%20to%20EU%20law.md)
- 📅 [Core deadlines and action checklist](wiki/en/analyses/Core%20horizontal%20legislation/Core%20horizontal%20legislation%20-%20deadlines%20and%20action%20checklist.md)
- 🔤 [Acronyms and glossary](wiki/en/concepts/Acronyms%20and%20glossary.md) (English and Chinese) · ❓ [Open questions](wiki/en/open-questions.md) (156 known gaps and points to verify)

> GitHub does not turn `[[wikilinks]]` into links. For clickable navigation use Option B or C.

**Option B – Open in Obsidian (recommended).** Install [Obsidian](https://obsidian.md/) (free) → *Open folder as vault* → choose this repository folder. All pages and legal texts are linked, with graph view and backlinks.

**Option C – Browse the website.** The same wiki is online at [legislationwiki.com/ch](https://legislationwiki.com/ch/chemicals/), with search and clickable links.

**Option D – Ask an AI.** Open the folder in Claude Code, GitHub Copilot, Cursor or Codex. The [`AGENTS.md`](AGENTS.md) file tells the assistant how the wiki is organised, so you can simply ask *"What must an importer of a new chemical substance do in China, and since when?"* – in English or Chinese – and get an answer with citations. More prompts are in the [prompt library](workflows/03-prompt-library.md).

## 3. Build and grow your own wiki with AI

The wiki follows the **[LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** described by **Andrej Karpathy**: you collect the raw sources, an AI assistant writes and maintains an interlinked Markdown wiki, and strict rules (citations, open questions, no guessing) keep it honest.

```mermaid
flowchart LR
    A[Official Chinese<br/>websites] -->|convert| B[legal-texts/<br/>Markdown]
    B -->|ingest with AI| C[sources<br/>one summary per text]
    C --> D[legislation<br/>concepts · entities]
    D --> E[analyses<br/>core + 3 industries]
    E --> F[hubs: index · overview<br/>log · open questions]
    F --> G[every page in<br/>English and 中文]
```

| File | Use it to |
|---|---|
| [01 – Workflows and rules](workflows/01-workflows-and-rules.md) | The full operating guide: structure, page rules, bilingual parity, ingest, query, lint |
| [02 – Writer brief template](workflows/02-writer-brief-template.md) | Brief for one AI writer, or for several parallel AI agents on a large ingest |
| [03 – Prompt library](workflows/03-prompt-library.md) | Copy-paste prompts: ask questions, ingest new texts, lint, add an industry |
| [AGENTS.md](AGENTS.md) | Short schema that AI coding assistants read automatically |
| [tools/](tools/) | `check_wiki.py` (link, quality and EN/ZH parity checks), `TERMS.md`, `registry.json` |

---

## Repository layout

```
cn-chemical-legislation-wiki/
├── legal-texts/                 12 legal texts in Markdown
│   ├── core-horizontal/         10 texts
│   └── industries/              2 texts
├── wiki/                        Obsidian-compatible
│   ├── en/                      88 English pages
│   └── zh/                      88 Simplified Chinese pages, same folders
│       ├── sources/             one summary per legal text
│       ├── legislation/         one page per act
│       ├── concepts/  entities/ cross-cutting topics, authorities
│       └── analyses/            core analyses + 3 industry folders
├── workflows/                   how to build and maintain the wiki with AI
├── tools/                       check_wiki.py · TERMS.md · registry.json
├── AGENTS.md                    instructions for AI assistants
└── .obsidian/                   ready-made Obsidian settings
```

## Quality and limits – please read

- **Research aid, not legal advice.** Texts were converted automatically and the wiki was written with an AI assistant under strict citation rules. Only the official Chinese text is authoritative; always check it at the source before relying on an obligation, limit value or date.
- **English terms are partly unofficial.** Where no official English title or term exists, the wiki gives its own translation and says so.
- **Not included:** implementing catalogues (hazardous chemicals, hazardous waste, IECSC, key controlled new pollutants), national standards (GB) and local rules. Hong Kong, Macao and Taiwan are out of scope.
- **Hazardous chemicals:** the text of Order No. 591 is the 2011 version; check later amendments.
- **Status date:** December 2026.
- **Known gaps are documented, not hidden:** 156 numbered items in [`wiki/en/open-questions.md`](wiki/en/open-questions.md).

## Acknowledgements

- **[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** by **Andrej Karpathy** – the idea this project is built on: immutable raw sources, an LLM-maintained Markdown wiki, a schema file (`AGENTS.md`), and the ingest / query / lint operations with an index and a log. This repository applies that pattern to Chinese chemical law and adds article-level citations, an open-questions register, the industry alignment structure and a full second language.
- The **National People's Congress**, the **State Council**, the **Ministry of Ecology and Environment** and the other ministries whose official websites publish the legal texts.

## Contributing

Corrections and new rules are welcome. Open an issue or a pull request, and follow the page rules in [workflows/01-workflows-and-rules.md](workflows/01-workflows-and-rules.md). Before submitting, run `python tools/check_wiki.py`.

## License

- **Legal texts** (`legal-texts/`): laws, regulations and their official translations are not protected by copyright in China (Copyright Law of the PRC, Art. 5). Only the official publications are authoritative.
- **Wiki and workflows** (`wiki/`, `workflows/`, `AGENTS.md`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) – free to use and adapt with attribution.
- **Tools** (`tools/`): MIT.

See [LICENSE.md](LICENSE.md).

**How to cite:** *China Chemical Legislation Wiki (2026). Legislation Wiki – [https://legislationwiki.com/ch/](https://legislationwiki.com/ch/chemicals/).*

<div align="center">

⭐ **If this saves you time, please star the repository and share it with your regulatory colleagues.** ⭐

[legislationwiki.com](https://legislationwiki.com/)

</div>
