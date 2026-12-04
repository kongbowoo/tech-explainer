# Tech Explainer

**Turn expert-oriented technical documents into beginner-friendly, traceable companion guides with a built-in quality review.**

[English](README_EN.md) · [简体中文](README.md)

![Version](https://img.shields.io/badge/version-1.6.0-blue) ![Language](https://img.shields.io/badge/language-English%20%7C%20Simplified%20Chinese-brightgreen) ![Category](https://img.shields.io/badge/category-Documentation-lightgrey)

Tech Explainer is a documentation skill for explaining complex technical material to readers who are new to the subject. It does more than summarize or rephrase the source: it identifies unfamiliar concepts, orders them by prerequisite relationships, explains each concept in accessible language, and connects the explanations back to the original document.

A mandatory seven-dimension review is built into the delivery workflow. It checks technical accuracy, completeness, consistency, readability, punctuation, AI-generated writing patterns, and colloquial language.

The skill is suitable for cybersecurity, cloud-native systems, AI/LLM infrastructure, network protocols, distributed systems, software architecture, and other terminology-heavy technical domains.

## Contents

- [What It Does](#what-it-does)
- [Core Workflow](#core-workflow)
- [Seven-Dimension Quality Review](#seven-dimension-quality-review)
- [Design Principles](#design-principles)
- [Quick Start](#quick-start)
- [Companion Skills](#companion-skills)
- [Deliverables](#deliverables)

## What It Does

| Capability | What It Does | Typical Output |
|---|---|---|
| Concept extraction | Finds terminology, algorithms, and mechanisms that beginners may not understand | Concept inventory and prerequisite map |
| Dependency ordering | Organizes concepts from foundations to mechanisms and use cases | Beginner-oriented document outline |
| Accessible explanation | Combines precise definitions, useful analogies, and technical explanations | Standalone companion guide |
| Source traceability | Links explanations to source sections, pages, figures, tables, or data | Traceable references to the original |
| Terminology management | Audits newly introduced jargon and consolidates terminology | Self-introduced term audit and glossary |
| Diagram design | Selects architecture, process, timeline, state-machine, or comparison diagrams | Diagrams aligned with the explanations |
| Quality review | Reviews content and writing across seven dimensions, then revises and rechecks | Prioritized findings and a reviewed deliverable |

## Core Workflow

The skill combines explanation generation and quality control into one workflow:

1. **Understand the source**: Identify its purpose, audience, technical scope, and key claims.
2. **Extract concepts**: Build a list of concepts a beginner needs to understand, including terms introduced by the explanation itself.
3. **Order prerequisites**: Arrange concepts by dependency, covering foundations before mechanisms and use cases.
4. **Explain concepts**: Provide accurate definitions, appropriate analogies, and the underlying technical mechanisms.
5. **Trace to the source**: Reference relevant sections, pages, figures, tables, or data. Never guess a location that cannot be established.
6. **Enrich the guide**: Audit new terminology, add a concise glossary, and design diagrams where visualization materially improves understanding.
7. **Review and revise**: Run the seven-dimension review, fix confirmed issues, and recheck affected prose, glossary entries, and diagrams.

## Seven-Dimension Quality Review

Every deliverable must be reviewed across these dimensions:

| Dimension | What Is Checked |
|---|---|
| Accuracy | Technical claims, parameters, versions, and workflows against source or implementation evidence |
| Completeness | Prerequisites, dependencies, steps, boundaries, and failure scenarios |
| Consistency | Terminology, data, sections, prose, tables, and diagrams |
| Readability | Structure, sentence clarity, explanation order, and suitability for the intended audience |
| Punctuation | Consistent full-width/half-width punctuation, quotation marks, and brackets in Chinese text |
| AI writing patterns | Filler, translation-like phrasing, mechanical transitions, empty modifiers, and formulaic parallelism |
| Colloquial language | Whether wording, headings, and diagram labels match the formality of technical documentation |

Findings are grouped into factual errors, omissions or inconsistencies, and expression improvements. Verifiable technical claims should be checked against source code, configuration, or actual call paths when available. Anything that cannot be verified must be marked as unverified; evidence must never be fabricated. By default, the skill fixes confirmed issues and reviews the affected content again.

## Design Principles

- **Build foundations first**: Concept dependencies determine the explanation order. Do not explain unfamiliar terms with even less familiar jargon.
- **Use accurate analogies**: Analogies establish intuition, but the explanation must return to the actual technical mechanism. Omit analogies when the mapping is weak.
- **Preserve traceability**: Distinguish source facts, supplementary background, analysis, inference, and recommendations.
- **Make diagrams earn their place**: Choose diagrams based on the mechanism being explained. Review diagram labels for terminology and writing consistency too.
- **Review the whole deliverable**: The review includes prose, tables, captions, diagram labels, and the glossary.
- **Never invent verification**: Do not claim code, configuration, or runtime validation unless those sources were actually inspected.

## Quick Start

### Use with a Skill-compatible assistant

For Claude Code, clone this repository into your personal skills directory:

```bash
git clone https://github.com/kongbowoo/tech-explainer.git ~/.claude/skills/tech-explainer
```

For project-level use, place the repository contents under:

```text
.claude/skills/tech-explainer/
  SKILL.md
```

Follow your agent's documentation for its supported skill directory. The main entry point is [`SKILL.md`](SKILL.md), which contains the complete workflow, writing rules, diagram requirements, and seven-dimension review criteria.

### Example Prompts

- "Explain this technical white paper to a complete beginner and retain references to the source sections."
- "Create a beginner-friendly companion guide for this architecture design, including the diagrams needed to understand it."
- "Explain the algorithm in this paper, starting with the prerequisite concepts."
- "Review this guide for technical accuracy, AI-like writing, and colloquial language, then revise it."

## Companion Skills

- **diagram-design**: Design and generate architecture, process, timeline, state-machine, and comparison diagrams.
- **docx**: Convert the Markdown guide into a Word document when requested, preserving image references.

The seven-dimension document review is built directly into Tech Explainer and does not require a separate document-review skill. If a companion skill or image-generation capability is unavailable, state the limitation clearly. Never claim that an image or file was generated when it was not.

## Deliverables

Depending on the task, Tech Explainer can produce:

- A concept inventory, prerequisite map, and beginner-oriented outline
- A standalone technical explanation in Markdown
- References connecting explanations to source sections, pages, figures, tables, or data
- A concise glossary covering source terms and newly introduced terms
- Supporting architecture, process, timeline, state-machine, or comparison diagrams
- A seven-dimension review report, revised document, and list of items that remain unverified

---

**Start here:** [`SKILL.md`](SKILL.md) · **简体中文文档：** [`README.md`](README.md)
