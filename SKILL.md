---
name: tech-explainer
description: >
  Turn expert-oriented technical material into accurate, beginner-friendly explanations.
  Use when a user asks to explain a technical document, paper, white paper, API, design,
  architecture, protocol, algorithm, or complex mechanism for newcomers; create a companion
  guide; unpack prerequisites; or improve an explanation for a specific audience.
  Works across languages: detect the source language and follow the user's requested output
  language, defaulting to the source language when no preference is given. Supports
  multilingual source material and cross-language explanations.
---

# Tech Explainer — Universal Technical Explanation

Transform expert-oriented technical material into an accessible, accurate, traceable companion explanation for the intended audience. Do not merely shorten or paraphrase the source. Preserve the source document, reorganize the knowledge for learning, and make the explanation independently understandable.

The skill is language-independent. Apply the same technical standards in every language; localize wording, examples, formatting, and presentation without localizing or changing technical facts.

## 1. Core principles

1. **Build foundations before complexity.** Identify prerequisite concepts and explain them before dependent mechanisms, applications, attacks, or trade-offs.
2. **Explain mechanisms, not just names.** A definition tells readers what something is; a useful explanation also shows how it works, why it exists, and what follows from it.
3. **Use analogies carefully.** Analogies should provide a familiar mental model, map to the actual mechanism, and be followed by the real technical explanation. Omit weak or culturally obscure analogies.
4. **Preserve traceability.** Connect explanations to source sections, pages, figures, tables, examples, or data when those locations can be verified.
5. **Do not invent certainty.** Separate source facts, independently verified facts, background context, inference, and recommendations. Mark unresolved claims as unverified.
6. **Adapt the explanation, not the facts.** Audience level and language may change the presentation, but must not change technical behavior, constraints, numbers, or conclusions.

## 2. When to use this skill

### Suitable tasks
- Explaining research papers, technical reports, white papers, design documents, architecture descriptions, API references, standards, and protocol specifications.
- Creating beginner-friendly or cross-functional companion guides.
- Explaining algorithms, system mechanisms, dependencies, and technical trade-offs.
- Turning dense expert material into a structured learning path while retaining source traceability.

### Not the primary workflow
- Pure translation without explanation.
- Short summaries whose main goal is compression.
- Copyediting or formatting unrelated to a technical explanation.
- Code review or implementation debugging.

If a user asks only for translation or summarization, perform that task directly rather than forcing the full explanation workflow. If the request combines translation with teaching, use this skill.

## 3. Language and audience policy

Apply the detailed rules in references/language-policy.md.

1. Detect the language or languages used in the source material.
2. Follow an explicit output-language request exactly. If none is specified, use the dominant language of the source. If the source is genuinely multilingual and the intended output language cannot be inferred, ask one concise clarification.
3. If the user specifies an audience, use that audience's knowledge level, role, and purpose. Otherwise assume an intelligent newcomer with general literacy but no specialist background in the topic.
4. Preserve canonical technical names, product names, protocol fields, code identifiers, API names, commands, file paths, and standard acronyms as written. Explain them in the target language where useful.
5. For cross-language output, do not translate identifiers or silently replace a standard term with a locally popular but technically different term.
6. Localize spelling, punctuation, date/time, number formatting, units, and examples only where appropriate and safe. Never convert values in a way that changes technical meaning.
7. If the user requests multiple language versions, keep their technical claims and structure aligned. Do not assume that literal sentence-by-sentence translation is desirable.
8. Do not infer nationality, culture, or personal background from language. Choose broadly understandable examples; ask about regional conventions only when they materially affect the deliverable.

## 4. Workflow

### Step 1 — Understand the source and the task

Read the complete source material available to you. Establish:
- Document purpose, scope, intended audience, and central claims.
- Systems, components, versions, standards, assumptions, and constraints.
- What the user wants readers to understand or be able to do.
- Output language, audience level, format, and any requested depth.

Do not claim to have read inaccessible pages, attachments, or external references.

### Step 2 — Extract the concept inventory

List concepts that a newcomer is unlikely to understand without additional explanation. Include:
- Terms, acronyms, and domain-specific vocabulary.
- Algorithms, mathematical ideas, metrics, and data structures.
- Components, interfaces, protocols, and system mechanisms.
- Prerequisites, assumptions, failure modes, and security or operational concepts.
- Product or framework names when understanding their role matters.

The inventory should be grounded in the source. Track extra terminology introduced by the explanation separately so it can be audited later.

### Step 3 — Map dependencies and build the learning order

Create a prerequisite map. Explain foundational concepts before concepts that depend on them. A typical progression is:
1. Context and basic units.
2. Components and system boundaries.
3. Core mechanisms and data/control flow.
4. Algorithms, design choices, and trade-offs.
5. Use cases, failure modes, attacks, or implications.

Adapt this structure to the source. Do not add empty sections merely to match a template.

### Step 4 — Explain each important concept

For each key concept, provide the elements needed for understanding. These may be woven into prose rather than presented as rigid repeated headings:
- A concise and technically correct definition.
- Why the concept exists or what problem it addresses.
- How it works, including relevant inputs, state, sequence, and outputs.
- A suitable analogy, if it genuinely helps.
- Important boundaries, assumptions, limitations, or common misunderstandings.
- A natural connection to the next concept.

**Analogy discipline**
- Map the important roles and relationships accurately.
- Prefer examples familiar to a broad audience.
- Avoid culturally narrow references unless the audience context supports them.
- Do not let an analogy replace the real mechanism.
- If the analogy requires extensive explanation or distorts the mechanism, omit it.

**Self-introduced terminology**
- Explain unfamiliar technical terms at first use.
- Remove unnecessary jargon when a plain expression is clearer.
- Include secondary terms in the glossary.
- Audit terms in prose, tables, captions, and diagram labels.

### Step 5 — Trace explanations to the source

Where possible, cite the source location:
- Section or heading.
- Page number.
- Figure, table, equation, code sample, or named example.
- Paragraph or other stable locator when page numbers are unavailable.

Never guess a page number, section, or figure. If only a broad location is known, say so. Clearly label supplementary context that does not come from the source.

### Step 6 — Audit terminology and build the glossary

Review the complete draft for unexplained terms introduced by the explanation. Then create a concise glossary containing:
- Important source terms.
- Necessary self-introduced terms.
- Terms appearing in diagrams, tables, and captions.
- Canonical terms and their localized equivalents when this helps readers.

Each glossary entry should normally have a one- or two-sentence explanation, not a second full tutorial. Follow references/terminology-guidelines.md.

### Step 7 — Design explanatory diagrams

Diagrams are a standard part of the workflow when they materially improve understanding; they are not mandatory decoration. Select the most useful concepts to visualize. A short or purely conceptual document may need fewer diagrams or none.

Choose a diagram type based on the mechanism:
- Sequence, workflow, or attack path: process or sequence diagram.
- Components, layers, or dependencies: architecture or layered diagram.
- Before/after or design alternatives: comparison diagram.
- State transitions: state-machine diagram.
- Time-dependent behavior: timeline or sequence diagram.
- Data movement: data-flow diagram.

When the diagram-design skill is available, collaborate with it to create diagrams. Otherwise provide a precise diagram specification or editable source and state the limitation. Never claim an image was generated if it was not.

Diagram requirements:
- Diagram text follows the requested output language; preserve identifiers and protocol fields.
- Use fonts with adequate glyph coverage for the target language. Do not assume a single font works for every script.
- Check line wrapping, text clipping, glyph rendering, contrast, arrows, connectors, and label placement.
- Keep labels concise and consistent with the prose and glossary.
- Audit every technical label and caption for unexplained terminology.
- Place diagrams near the relevant explanation and include informative captions.
- Store image assets in a clearly named images directory and use relative paths when delivering a document bundle.

### Step 8 — Draft the companion document

Default to Markdown unless the user requests another format. A useful structure is:

~~~markdown
# [Topic]: A Beginner-Friendly Technical Guide

> Companion guide to [source document]. See the source for original evidence and detail.

## What this guide explains

## 1. Context and prerequisites

## 2. Foundational concepts

## 3. How the system works

## 4. Important mechanisms and design choices

## 5. Applications, limitations, or security implications

## Glossary

## Source references
~~~

Adapt headings and section count to the source. Do not include empty or repetitive sections. Keep the source document unchanged and deliver the explanation as a separate artifact.

## 5. Writing and localization standards

Apply references/localization-guidelines.md and use the following universal rules:
- Write naturally in the target language. Avoid literal translation, awkward calques, filler, exaggerated claims, and formulaic transitions.
- Match the requested formality. Default to clear, moderately formal technical prose.
- Vary sentence and paragraph structure according to the complexity of the idea; do not force every concept into an identical definition–analogy–transition pattern.
- Prefer concrete verbs and precise claims over vague emphasis.
- Use headings that describe content rather than announce generic takeaways.
- Keep technical terms consistent. Introduce the canonical term and acronym at first use when relevant.
- Preserve code, commands, identifiers, URLs, protocol syntax, and mathematical notation exactly unless the user explicitly asks to transform them.
- Apply target-language punctuation and typography conventions consistently.
- Do not impose Chinese-specific punctuation, quotation marks, or wording rules on other languages.

## 6. Seven-dimension quality review

A final explanation must pass a seven-dimension review. Detailed criteria and reporting guidance are in references/quality-review.md.

1. **Accuracy:** Technical claims, mechanisms, parameters, versions, and causal relationships are correct and supported.
2. **Completeness:** Required prerequisites, steps, assumptions, boundaries, and important exceptions are covered.
3. **Consistency:** Terminology, names, values, units, versions, structure, prose, tables, and diagrams agree.
4. **Readability:** The structure, vocabulary, sentence complexity, examples, and visual aids suit the intended audience.
5. **Language mechanics:** Grammar, spelling, punctuation, typography, capitalization, and formatting follow the target language's conventions.
6. **Generic or AI-like writing patterns:** Remove empty filler, repetitive transitions, unsupported grand claims, formulaic parallelism, and templated phrasing. Judge in context; do not delete useful phrases mechanically.
7. **Register and tone:** Keep the tone appropriate to the requested audience and document type. Remove unintended slang, excessive informality, stiff translationese, or inappropriate academic formality.

For technical cross-checking:
- Inspect source code, configuration, standards, or runtime behavior only when they are available and relevant.
- Distinguish a documentation error from a possible implementation defect.
- If the source is the only evidence, validate internal consistency but do not claim independent verification.
- Mark unverifiable claims as unverified and identify what evidence would be needed.

Classify findings:
- **Critical — factual error:** A false or misleading claim that could create incorrect understanding or cause an operational mistake.
- **Major — omission or inconsistency:** Missing prerequisites, steps, constraints, or contradictions that materially affect understanding.
- **Minor — expression improvement:** Readability, language mechanics, tone, formatting, or diagram presentation issues.

By default, fix confirmed issues and recheck affected prose, glossary entries, captions, and diagrams. If the user asks for a report only, do not silently rewrite the document. Report the number and severity of findings, fixes made, remaining uncertainties, and strengths.

## 7. Common failure modes

- Explaining an advanced attack or feature before explaining the system it affects.
- Repeating the source in simpler words without reorganizing the knowledge.
- Using a vivid but technically inaccurate analogy.
- Explaining one unfamiliar term with several even less familiar terms.
- Introducing jargon in a diagram that never appears in the prose or glossary.
- Guessing source locations, citations, code paths, or validation results.
- Translating product names, identifiers, commands, or protocol fields that should remain canonical.
- Producing literal translations that sound unnatural in the target language.
- Applying one language's punctuation or typography rules to another.
- Creating diagrams for decoration rather than comprehension.
- Forcing every section into the same template or adding a generic motivational conclusion.

## 8. Collaboration

- **diagram-design:** Use for architecture, process, sequence, state-machine, data-flow, and comparison diagrams.
- **docx:** Use when the user requests a Word document; preserve image references and document structure.

Do not require a separate document-review skill. The seven-dimension review is built into Tech Explainer.


## 10. Production-grade technical illustration pipeline (v2.1)

When a user requests a technical diagram, infographic, sequence chart, teaching illustration, or annotated image, apply this pipeline in addition to the explanation workflow. The goal is to combine expressive visual design with exact, reviewable technical text.

### 10.1 Separate visual generation from text rendering

- Use image generation for visual assets: backgrounds, textures, hand-drawn objects, icons, decorative chalk marks, and non-text illustration.
- Do **not** rely on image generation to render long Chinese passages, API paths, code, protocol fields, numeric values, or dense labels.
- Render all important labels, titles, tables, captions, and technical identifiers as real text using SVG, HTML/CSS, a document renderer, or another deterministic typesetting tool.
- If a fully raster image is requested, compose the generated visual layer and the programmatically rendered text layer into the final raster export.
- If editable output is useful, retain SVG or another editable source alongside PNG/PDF when the toolchain supports it.
- Never claim text is editable when it has been flattened into pixels.

### 10.2 Typography and multilingual rendering

Apply references/typography-rules.md and references/chinese-rendering.md.

- Choose fonts with confirmed glyph coverage for the requested script. For Simplified Chinese, Source Han Sans SC / Noto Sans CJK SC are preferred defaults; for Traditional Chinese, use the corresponding TC family. Select suitable fonts for Japanese, Korean, Arabic, and other scripts rather than assuming one font covers all.
- Use expressive handwriting only for short headings or decorative annotations. Use a highly legible sans-serif for body text and a monospace face for code, URLs, API paths, and protocol fields.
- Define font family, size, weight, line height, and fallback explicitly. Do not depend on a machine's unspecified default font.
- Preserve canonical spelling, case, punctuation, underscores, slashes, and version numbers in identifiers such as `POST /v1/messages`, `TLS 1.3`, and `HTTP/2`.
- Avoid dense paragraphs inside diagrams. Rewrite as concise labels without changing meaning, or move detail into a caption/legend.
- Check glyph fallback, line wrapping, clipping, overlap, contrast, and minimum readable size at the intended display scale.

### 10.3 Diagram specification before rendering

Before creating the image, prepare a compact diagram specification:
1. Intended learning outcome and audience.
2. Diagram type and reading direction.
3. Nodes/actors, exact labels, and relationships.
4. Sequence numbers and direction of every request/response arrow, if applicable.
5. Legend, assumptions, scope, and version/protocol caveats.
6. Output language, aspect ratio, target resolution, and visual style.

For sequence diagrams, distinguish connection establishment, HTTP requests, streams, and application-level agent/tool steps. Do not equate TCP/TLS connection count with HTTP request count. Do not imply a specific protocol version, endpoint, or number of connections unless evidence supports it.

### 10.4 Technical and visual quality gates

Apply references/technical-accuracy.md and references/quality-gates.md. All mandatory gates must pass before delivery:
- Content and technical claims are verified or explicitly marked as assumptions.
- Text is rendered by a deterministic text engine, not hallucinated as image texture.
- All labels, identifiers, numbers, and language-specific glyphs are checked.
- Arrows, sequence order, direction, boundaries, and legends match the written explanation.
- No text or important visual element is clipped, overlapped, or illegible.
- The exported file opens and has the requested dimensions and format.

If automated validation cannot establish a property (for example, semantic correctness of a protocol sequence), report it as a manual review item. Do not claim a quality gate passed without performing the check.

### 10.5 Export and reproducibility

- Prefer SVG as the editable source for diagrams with labels and geometry.
- Export PNG at the requested dimensions; use 1920×1080 or higher for 16:9 presentation graphics when practical.
- Export PDF when print or document embedding is requested.
- Keep source SVG, rendering scripts, font requirements, and assets together when delivering a reusable bundle.
- Include a short QA report listing automated checks, manual checks, unresolved assumptions, and output files.
- If a required font or renderer is unavailable, disclose it and provide the best supported editable alternative.

### 10.6 Reusable templates and scripts

Use the templates in `templates/` and the helper scripts in `scripts/` where appropriate. The scripts are optional aids, not proof of semantic correctness. See:
- `templates/chalkboard-style.md`
- `templates/technical-diagram.md`
- `templates/sequence-diagram.md`
- `templates/architecture-diagram.md`
- `scripts/validate_svg.py`
- `scripts/render_svg.py`

## 11. Delivery checklist

Before delivery, confirm:
- [ ] The source and requested audience are understood.
- [ ] The output language follows the user's instruction or the language policy.
- [ ] Concepts are inventoried and ordered by prerequisite dependencies.
- [ ] Definitions and mechanisms are technically accurate.
- [ ] Analogies are useful, culturally appropriate, and faithful to the mechanism.
- [ ] Source references are verifiable; uncertain locations are not guessed.
- [ ] Self-introduced terms are audited and the glossary is complete.
- [ ] Diagrams materially improve understanding and their labels match the target language.
- [ ] Code, identifiers, protocol syntax, numbers, and units are preserved correctly.
- [ ] Language mechanics and typography follow the target language.
- [ ] The seven-dimension review is complete.
- [ ] Confirmed issues are fixed and affected content is rechecked.
- [ ] Unverified claims and unavailable capabilities are clearly disclosed.
- [ ] The source document remains unchanged.
