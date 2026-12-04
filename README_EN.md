# tech-explainer

**A beginner-friendly companion-document skill for technical materials**

[简体中文](README.md) | [English](README_EN.md)

- Skill name: `tech-explainer`
- Version: `1.6.0`
- Author: `kongbowoo`
- Category: `documentation`
- Primary language: Chinese; English trigger phrases are supported.

## Purpose

Turn expert-oriented technical documents into standalone companion guides that beginners can understand. The workflow covers dependency-ordered concept explanations, accurate everyday analogies, source-document references, terminology audits, a glossary, concept-driven diagrams, and a mandatory seven-dimension quality review before delivery: accuracy, completeness, consistency, readability, punctuation, AI-generated writing patterns, and colloquial language.

This skill is intended for research reports, design documents, white papers, academic papers, API documentation, and architecture descriptions.

It is not intended for simple summarization, translation, formatting cleanup, or code review.

## Installation

For Claude Code, clone this repository into your personal skills directory:

```bash
git clone https://github.com/kongbowoo/tech-explainer.git ~/.claude/skills/tech-explainer
```

For project-level use, place the repository contents under:

```text
.claude/skills/tech-explainer/
  SKILL.md
```

Check your agent's documentation for its supported skill directory.

## Example prompts

- Explain this technical white paper to someone with no technical background.
- Create a beginner-friendly companion guide for this architecture design.
- Break down the underlying principles so a new team member can understand them.
- Explain this technical document for beginners.

## Related skills

Optional companion skills:

- `diagram-design`: create architecture, process, timeline, state, and comparison diagrams.
- `doc-review`: the seven-dimension review is built into this skill; use the standalone skill for reviewing other documents or deeper specialized reviews.
- `docx`: convert the resulting Markdown guide into a Word document.

If a related skill or diagram-generation capability is unavailable, state the limitation clearly. Do not claim that image files were generated when they were not.

## Files

- `SKILL.md`: full skill definition and workflow.
- `README.md`: Simplified Chinese documentation.
- `README_EN.md`: this English overview.
