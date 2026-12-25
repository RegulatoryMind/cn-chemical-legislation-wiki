# Prompt library

Copy-paste prompts for an AI assistant opened in this repository folder (Claude Code, GitHub Copilot agent mode, Cursor, Codex …). Most tools read [`AGENTS.md`](../AGENTS.md) automatically; if not, start with prompt 0.

### 0. Load the rules
```
Read AGENTS.md and workflows/01-workflows-and-rules.md. Confirm in 5 bullets how the wiki is organised and which rules you must follow before changing any page.
```

### 1. Ask a question (with citations)
```
Using the wiki (start from wiki/en/index.md), answer: <your question>.
Cite wiki pages and the article for every fact. If the wiki does not cover it, say so and tell me which legal text to check. Do not answer from memory.
```
中文：
```
请使用本Wiki（从 wiki/zh/索引.md 开始）回答：<您的问题>。
每个事实都要注明Wiki页面和条文号。如果Wiki没有涵盖，请直接说明，不要凭记忆回答。
```
Examples:
- *What did the 2026 New Chemical Substances Registration Measures change from MEE Order No. 12?*
- *Which permits does a site need to use or sell hazardous chemicals?*
- *Is an insecticide spray for household use a pesticide in China?*
- *Which article of the Ecological Environment Code replaced a given article of the Solid Waste Law?*

### 2. Save an answer as an analysis
```
Save your last answer as a new analysis page in wiki/en/analyses/<folder>/ and its Chinese counterpart in wiki/zh/analyses/<folder>/, following the page rules. Add both to tools/registry.json, the indexes and the logs, then run python tools/check_wiki.py.
```

### 3. Ingest a new legal text
```
I added <file> to legal-texts/<core-horizontal|industries>/. Run the ingest workflow (workflows/01-workflows-and-rules.md, section 6) in both languages: check what the text really contains, write the source summary, create or update the other pages and the hubs, run python tools/check_wiki.py and report.
```

### 4. Lint the wiki
```
Run the lint workflow (section 8): contradictions, superseded claims, dates that have passed, orphan pages, differences between the English and Chinese pages. Fix what you can, add the rest to the open questions in both languages, log it and run python tools/check_wiki.py.
```

### 5. Add a new industry
```
Add the industry "<name>". Its sector laws are <files in legal-texts/industries/>. Create the three industry pages in both languages, add a row to "Industries - start here" and to the alignment matrix, and update the hubs.
```

### 6. Check a product against the wiki
```
My product: <type, intended use and claims, key ingredients with CAS numbers, packaging, made in China or imported>. Using the wiki, list which core and sector rules apply, the main obligations with article and deadline, and the open risks. Mark every point you could not confirm from the wiki.
```
