# Tech Explainer — Global Edition

**Turn expert technical material into accurate, accessible, traceable explanations across languages.**

[简体中文](README.md) · [繁體中文](README_ZH-TW.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md)

![Version](https://img.shields.io/badge/version-2.1.0-blue) ![Languages](https://img.shields.io/badge/languages-Multilingual-brightgreen) ![Type](https://img.shields.io/badge/type-Skill-lightgrey)

Tech Explainer is a universal technical explanation skill for a global audience. It does more than summarize or rephrase expert material: it identifies unfamiliar concepts, maps prerequisites, explains real technical mechanisms, and builds a learning path through source traceability, terminology management, diagrams, and quality review.

**Core principle: Technical accuracy is universal; explanations are localized.**

## Contents

- [Capabilities](#capabilities)
- [Multilingual Design](#multilingual-design)
- [Workflow](#workflow)
- [Seven-Dimension Quality Review](#seven-dimension-quality-review)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Technical Illustration Pipeline](#technical-illustration-pipeline)
- [Companion Skills](#companion-skills)

## Capabilities

| Capability | Description |
|---|---|
| Concept extraction and ordering | Identify unfamiliar terms, algorithms, and mechanisms; order them by prerequisite dependencies |
| Mechanism-first explanations | Explain definitions, useful analogies, inputs, state, process, and outputs |
| Source traceability | Link explanations to verifiable sections, pages, figures, equations, code, or data |
| Multilingual terminology | Preserve canonical terms and identifiers while maintaining consistent localized equivalents |
| Localization | Adapt prose, punctuation, typography, and examples without changing technical facts |
| Typed diagrams | Select architecture, process, sequence, state-machine, data-flow, or comparison diagrams |
| Seven-dimension review | Review accuracy, completeness, consistency, readability, language mechanics, AI-like patterns, and register |

## Multilingual Design

- Accept multilingual source material and cross-language explanation requests.
- Follow an explicit output-language request.
- If no output language is specified, default to the dominant language of the source.
- Preserve code, commands, APIs, protocol fields, file paths, standard identifiers, and necessary canonical terms.
- Prefer terminology from standards, specifications, and official project documentation; include localized equivalents where useful.
- Adapt punctuation, numbers, dates, units, and typography to the target language and locale.
- Prefer broadly understandable analogies; localization must never change the underlying mechanism.
- Keep technical claims, caveats, and source references aligned across language versions, and review each version independently.

The repository currently provides project documentation in Simplified Chinese, English, Japanese, and Korean. The skill's language policy is not limited to these four languages.

## Workflow

1. **Understand the task:** Establish source scope, audience, learning goal, output language, and deliverable format.
2. **Extract concepts:** Inventory terminology, algorithms, mechanisms, and prerequisites.
3. **Map dependencies:** Explain foundations before mechanisms, applications, and implications.
4. **Explain mechanisms:** Combine precise definitions, useful analogies, and the actual technical process.
5. **Trace to the source:** Link explanations to verifiable source locations; never guess pages or sections.
6. **Manage terminology and diagrams:** Audit new terms, build a glossary, and design diagrams for key mechanisms.
7. **Produce diagrams:** Specify structure first, generate visual assets, and typeset all critical labels with SVG or deterministic rendering.
8. **Review and revise:** Run the seven-dimension review and illustration quality gates; fix confirmed issues and recheck affected content.

## Seven-Dimension Quality Review

| Dimension | What It Checks |
|---|---|
| Accuracy | Technical facts, mechanisms, parameters, versions, and causal relationships |
| Completeness | Prerequisites, key steps, assumptions, boundaries, and failure scenarios |
| Consistency | Terminology, data, units, prose, tables, diagrams, and parallel language versions |
| Readability | Structure, sentences, explanation order, analogies, and visual aids for the audience |
| Language mechanics | Grammar, spelling, punctuation, capitalization, and typography in the target language |
| AI-like writing patterns | Empty filler, mechanical transitions, formulaic parallelism, and translationese |
| Register and tone | Suitability for the intended reader, purpose, and formality |

Findings are classified as factual errors, omissions or inconsistencies, and expression improvements. Unverifiable technical claims must be marked as unverified. Evidence, code paths, and runtime results must never be fabricated.

## Quick Start

### Install for Claude Code

~~~bash
git clone https://github.com/kongbowoo/tech-explainer.git ~/.claude/skills/tech-explainer
~~~

For project-level use, place the repository under:

~~~text
.claude/skills/tech-explainer/
  SKILL.md
~~~

For other Skill-compatible agents and clients, follow their official installation instructions. The main entry point is [SKILL.md](SKILL.md).

### Example Prompts

- "Explain this English research paper in Simplified Chinese for a beginner."
- "Turn this Chinese architecture document into an English guide while preserving API and protocol fields."
- "Explain this Japanese specification for beginners and add a glossary and diagrams."
- "Explain this Korean technical report for newcomers and organize its key terminology."
- "Create Chinese and English companion guides and verify that their technical claims remain aligned."

## Project Structure

~~~text
tech-explainer/
├── SKILL.md
├── README.md
├── README_EN.md
├── README_JA.md
├── README_KO.md
├── references/
│   ├── illustration-style.md
│   ├── typography-rules.md
│   ├── chinese-rendering.md
│   ├── technical-accuracy.md
│   ├── quality-gates.md
│   ├── language-policy.md
│   ├── terminology-guidelines.md
│   ├── localization-guidelines.md
│   └── quality-review.md
├── templates/
│   ├── chalkboard-style.md
│   ├── technical-diagram.md
│   ├── sequence-diagram.md
│   ├── architecture-diagram.md
│   └── explanation-template.md
├── scripts/
│   ├── validate_svg.py
│   └── render_svg.py
└── tests/
    └── internationalization-test-cases.md
~~~

## Technical Illustration Pipeline

Version 2.1.0 adds a production workflow for technical illustrations. Use AI for visual assets such as chalkboard textures and hand-drawn objects; render Chinese text, technical labels, API paths, code, and chart annotations as real text with SVG or a deterministic typesetting tool. Before delivery, check font coverage, clipping, overlap, arrow direction, sequence logic, diagram consistency, and export dimensions.

- [Illustration style rules](references/illustration-style.md)
- [Typography rules](references/typography-rules.md)
- [Chinese rendering rules](references/chinese-rendering.md)
- [Technical accuracy rules](references/technical-accuracy.md)
- [Illustration quality gates](references/quality-gates.md)
- [Chalkboard template](templates/chalkboard-style.md)
- [Sequence diagram template](templates/sequence-diagram.md)
- [SVG validator](scripts/validate_svg.py)
- [SVG renderer](scripts/render_svg.py)

## Companion Skills

- **diagram-design:** Design architecture, process, sequence, state-machine, data-flow, and comparison diagrams.
- **docx:** Convert Markdown explanations to Word when requested.

The seven-dimension review is built into Tech Explainer; no separate document-review skill is required. If a companion skill or image-generation capability is unavailable, state the limitation clearly. Never claim an image or file was generated when it was not.

## Documentation and Policies

- [Language policy](references/language-policy.md)
- [Terminology guidelines](references/terminology-guidelines.md)
- [Localization guidelines](references/localization-guidelines.md)
- [Seven-dimension quality review](references/quality-review.md)
- [Internationalization test cases](tests/internationalization-test-cases.md)
- [Explanation template](templates/explanation-template.md)

---

**Start here:** [SKILL.md](SKILL.md)
