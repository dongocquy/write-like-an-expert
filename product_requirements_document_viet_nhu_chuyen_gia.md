# PRODUCT REQUIREMENTS DOCUMENT (PRD)

**Project Name:** `viet-nhu-chuyen-gia` (Vietnamese Executive & Expert Writing Skill)

**Version:** 1.0.0 | **License:** MIT

**Compatibility:** Claude Code, Cursor, Gemini CLI, OpenCode CLI, Codex, Antigravity CLI (`SKILL.md` standard)

## 1. OVERVIEW & CORE SOLUTION

* **Problem Statement:** The upstream repository `anhnx000/viet-nhu-nguoi` effectively eliminates AI-sounding phrasing at the sentence level. However, in executive, strategic, and domain-expert communications (C-level reports, project proposals, thought-leadership blogs, podcasts), writing must go beyond sounding human—it requires **persuasive, structured reasoning that drives immediate decisions**.

* **Core Solution (Two-Stage Pipeline):**

  1. **Stage 1 – Macro-Structure Engine (Thinking Frameworks):** Automatically selects and enforces 1 of 7 proven executive communication frameworks based on the user's intent.

  2. **Stage 2 – Micro-Humanizer & Fact-Guard Engine:** Refines Vietnamese prose to be crisp, authoritative, and free of LLM clichés while preserving domain terminology, executive tone, and 100% factual accuracy.

## 2. REPOSITORY DIRECTORY STRUCTURE

```
viet-nhu-chuyen-gia/
├── README.md                          # Setup guide, usage instructions, framework selection matrix
├── LICENSE                            # MIT License (preserving credit to anhnx000/viet-nhu-nguoi)
├── SKILL.md                           # Main orchestrator prompt for AI Agents
├── references/                        # Context-loaded domain guides
│   ├── 01-thinking-frameworks.md      # Detailed breakdown of the 7 frameworks + Vietnamese examples
│   ├── 02-anti-ai-patterns.md         # Blacklist of Vietnamese AI clichés & repetitive structures
│   ├── 03-register-and-pronouns.md    # Pronoun & tone matrix (C-level, Partners, Blog, Technical)
│   └── 04-fact-preservation.md        # Rules for locking numbers, proper nouns, negations, jargon
├── templates/                         # Project-level customization templates
│   ├── voice-profile.template.md      # Template for storing personal writing style preferences
│   └── pronoun-matrix.template.md     # Template for injecting pronoun rules into CLAUDE.md / AGENTS.md
├── scripts/                           # Automated QA scripts (Pure Python 3, zero external deps)
│   ├── scan_ai_voice.py               # AI-smell scorer (0-100) + structural repetition detector
│   ├── verify_facts.py                # Cross-checks numbers, dates, proper nouns, negations
│   └── check_framework.py             # Validates structural completeness of the chosen framework
└── benchmarks/                        # Standardized quality test suite
    ├── cases.json                     # 30+ real-world Vietnamese scenarios (Reports, Blogs, B2B)
    └── examples/
        ├── before-ai-slop.md          # Verbose, cliché-ridden LLM draft
        └── after-expert-prep.md       # Refined output processed through the skill

```

## 3. FUNCTIONAL MODULE SPECIFICATIONS

### 3.1. Thinking Framework Router (Macro-Structure)

The Agent determines the user's communicative goal and activates the corresponding framework (never printing raw structural tags like `[Kết luận]:` in the final output unless an outline is explicitly requested):

| User Intent / Context | Activated Framework | Mandatory Logical Flow | 
| ----- | ----- | ----- | 
| Defending a stance, debating, deciding on an option | **PREP** | **P**oint (Conclusion in sentence 1) $\rightarrow$ **R**eason $\rightarrow$ **E**xample (Data/case) $\rightarrow$ **P**oint (Actionable wrap-up) | 
| Pitching change, selling a solution, highlighting risks | **PAS** | **P**roblem (Current issue) $\rightarrow$ **A**gitate (Cost of inaction) $\rightarrow$ **S**olution (Targeted resolution) | 
| Strategic reports, C-level project proposals | **SCQA** | **S**ituation (Agreed baseline) $\rightarrow$ **C**omplication (New bottleneck) $\rightarrow$ **Q**uestion (Core issue) $\rightarrow$ **A**nswer (Strategic solution) | 
| Status updates, market/tech trend analysis | **What–So What–Now What** | **What** (Objective facts/data) $\rightarrow$ **So What** (Business impact) $\rightarrow$ **Now What** (Immediate next steps) | 
| Case studies, post-mortems, achievement reports | **STAR** | **S**ituation (Context) $\rightarrow$ **T**ask (Objective) $\rightarrow$ **A**ction (Execution) $\rightarrow$ **R**esult (Measurable outcome) | 
| Mindset-shift articles, team training/enablement | **BAB** | **B**efore (Current struggle) $\rightarrow$ **A**fter (Ideal future state) $\rightarrow$ **B**ridge (Methodology/tool) | 
| Personal blogs, podcast scripts, thought-leadership posts | **Story–Lesson–Application** | **Story** (Real experience) $\rightarrow$ **Lesson** (Core principle) $\rightarrow$ **Application** (How to apply) | 

### 3.2. Anti-AI Filter & Executive Register (Micro-Humanizer)

* **Zero-Tolerance Blacklist (Vietnamese):**

  * Cliché openings/closings: *"Trong bối cảnh hiện nay..."*, *"Trong kỷ nguyên số..."*, *"Không thể phủ nhận rằng..."*, *"Hy vọng những thông tin trên sẽ hữu ích..."*.

  * Artificial signposts: *"Nói một cách ngắn gọn:"*, *"Điều đáng chú ý là:"*, *"Quan trọng hơn cả:"*.

  * Repetitive contrast tic: Limit *"Không phải X, mà là Y"* to at most 1 occurrence per 1,000 words.

  * Machine-translated punctuation: Minimize overuse of colons (`:`) in `Bold Header: long explanation` bullet lists and em-dashes (`—`).

  * Chatbot filler: Strip all *"Chắc chắn rồi!"*, *"Dưới đây là..."* preambles.

* **Preserving Expert Authority:** Retain accurate industry terminology (avoid redundant parenthetical English translations like *"hiệu suất (performance)"* unless introducing a novel term), use formal Sino-Vietnamese vocabulary appropriately for governance/legal/technical contexts, and remove unsubstantiated hype adjectives (*"vô cùng tuyệt vời"*, *"đột phá vượt bậc"*).

### 3.3. Fact-Locking & Interactive Feedback

* **Fact-Locking:** Preserve 100% of numbers, percentages, dates, proper nouns, and degree/negation modifiers (*"chưa"*, *"chỉ"*, *"tối đa"*, *"không bao gồm"*). If concrete data is missing for the **Example (PREP)** or **Result (STAR)** sections, the Agent must pause to ask the user or insert a clear placeholder `[Điền số liệu thực tế]`. Never hallucinate metrics.

* **Pronoun & Live Learning:** Read pronoun rules from `CLAUDE.md` / `AGENTS.md` (or ask for the audience/seniority dynamic before drafting). Immediately log user style corrections into session memory.

## 4. QUALITY ASSURANCE SCRIPTS (`scripts/`)

Implement using pure Python 3 standard libraries (`re`, `json`, `sys`, `argparse`) with zero external dependencies:

1. `scan_ai_voice.py <file>`: Scans 6 AI-writing indicators, outputs a score from `0–100` (passing threshold: `< 15/100`), and pinpoints exact line numbers and offending phrases.

2. `verify_facts.py <source> <output>`: Extracts and compares all numbers, dates, proper nouns, and negation words between source notes and generated output (`PASS` / `MISMATCH`).

3. `check_framework.py <output> --framework <NAME>`: Verifies structural alignment with the selected framework (e.g., checking that a `PREP` draft opens with a direct assertive claim and includes concrete evidence).

## 5. STANDARD WORKFLOW IN `SKILL.md`

1. **Context & Register Check:** Load `voice-profile` or ask briefly about audience seniority and missing metrics.

2. **Framework Routing:** Select the optimal framework from the 7 options.

3. **Drafting (Pass 1):** Write strictly following the chosen framework structure, locked facts, and anti-AI rules.

4. **Self-Verification:** Run `scan_ai_voice.py` and `verify_facts.py`. If AI score `> 15` or facts mismatch $\rightarrow$ rewrite automatically (Pass 2).

5. **Clean Output:** Return only the final polished Vietnamese text without AI meta-commentary.

## 6. MASTER PROMPT FOR CODING AGENT

```
Act as a Senior AI Engineer & Technical Writer. Based on this PRD and referencing the architecture of https://github.com/anhnx000/viet-nhu-nguoi (MIT License), build the complete `viet-nhu-chuyen-gia` agent skill repository:

1. Create the full directory tree and all files specified in Section 2 (`README.md`, `LICENSE`, `SKILL.md`, `references/`, `templates/`, `scripts/`, `benchmarks/`).
2. Write a crisp, token-optimized `SKILL.md` with clear activation triggers, instructing the Agent to auto-select 1 of the 7 thinking frameworks (PREP, PAS, SCQA, What-So What-Now What, STAR, BAB, Story-Lesson-Application) and apply the Vietnamese anti-AI filter.
3. Author all 4 files in `references/` with practical Vietnamese examples tailored to technology, business management, and thought leadership.
4. Implement all 3 Python scripts in `scripts/` (`scan_ai_voice.py`, `verify_facts.py`, `check_framework.py`) using only Python 3 standard libraries, executable via CLI with clear diagnostic output.
5. Create the 2 benchmark comparison files in `benchmarks/examples/` (`before-ai-slop.md` and `after-expert-prep.md`) and run `scan_ai_voice.py` on both to demonstrate the AI-smell score dropping from >70 to <10.
6. Preserve proper MIT attribution to `anhnx000/viet-nhu-nguoi` in `LICENSE` and `README.md`.

```