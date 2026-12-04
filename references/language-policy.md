# Language Policy

## Purpose

This policy makes Tech Explainer language-independent while keeping technical meaning stable across languages. The skill may read one language and explain in another.

## Language selection

Apply this precedence order:

1. Explicit language requested by the user.
2. Language explicitly specified for the deliverable or audience.
3. Dominant language of the source material.
4. If the source has no clear dominant language and the target cannot be inferred, ask one short clarification.

Do not assume that the user's interface language is the desired output language. Do not infer nationality or cultural identity from language.

## Mixed-language sources

- Identify the language used for the main explanatory prose and the language of embedded quotations, code, identifiers, tables, and figures separately.
- Use the dominant prose language as the default output language.
- Preserve original language in quotations when exact wording matters; explain the quotation in the output language.
- Keep source-language technical identifiers and standard names intact.
- If different sections have materially different audiences or language requirements, state the chosen approach or ask for clarification.

## Output-language fidelity

- Write idiomatically in the requested language; do not translate sentence structure word for word.
- Use the target language's normal technical-writing register and terminology.
- Do not mix languages merely for stylistic effect. Retain English terms when they are canonical, widely used, or necessary to disambiguate.
- At first use, pair a localized term with its canonical term when useful. Example: 注意力机制 (attention mechanism).
- Preserve acronyms and expand them on first use when doing so helps the intended audience.
- For languages with different scripts or writing directions, check font coverage, line wrapping, punctuation, and layout.

## Locale-sensitive conventions

Follow the user's requested locale when known. Otherwise use broadly accepted conventions for the target language and avoid unnecessary regional assumptions.

Check as applicable:
- Spelling variant and vocabulary (for example, US or UK English).
- Punctuation, quotation marks, spacing, capitalization, and title case.
- Date, time, decimal, thousands-separator, and unit presentation.
- Numbering, list conventions, and heading hierarchy.
- Transliteration and treatment of loanwords.
- Text direction and script-specific typography.

Never silently convert technical values or units if conversion could affect interpretation. If a conversion is useful, show the original value and the converted value with units.

## Multiple language deliverables

When producing parallel versions:
- Maintain the same technical claims, caveats, examples, and source references.
- Use natural localized prose rather than literal translation.
- Keep section structure aligned where practical, but allow sentence and paragraph structure to differ.
- Keep glossary mappings consistent across versions.
- Record any language-specific adaptation that changes an example or formatting convention.
- Recheck every version independently; a correct source-language document does not guarantee a correct translation.

## Examples

| Source | User request | Output |
|---|---|---|
| English paper | No language specified | English explanation |
| English paper | Explain in Simplified Chinese | Simplified Chinese explanation |
| Chinese design document | Explain in English | English explanation |
| Japanese specification with English API names | No language specified | Japanese explanation; API names preserved |
| Mixed Chinese/English report | Produce English and Korean versions | Two aligned, independently reviewed versions |
