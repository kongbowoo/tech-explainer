# Localization Guidelines

## Universal writing standards

- Prefer clear, direct, idiomatic prose in the target language.
- Match the requested audience and formality.
- Explain the real mechanism after any analogy.
- Use concrete nouns and verbs; avoid inflated adjectives and unsupported certainty.
- Vary sentence structure naturally. Do not force each concept into the same template.
- Keep headings informative and avoid generic motivational endings.
- Preserve nuance, conditions, limitations, and uncertainty.

## Cultural adaptation

- Prefer examples that are broadly understandable across regions.
- Do not assume a reader's country, education system, workplace norms, currency, or cultural background from their language.
- Replace a culturally specific analogy only when it would materially obstruct understanding; preserve the underlying technical mapping.
- Do not use stereotypes or national comparisons as explanatory shortcuts.
- If a regional example is important, identify the region and explain any unfamiliar context.

## Formatting and typography

Follow the target language and locale rather than applying a single global punctuation rule.

Check:
- Punctuation and quotation mark conventions.
- Spacing between scripts, numbers, units, and Latin abbreviations.
- Capitalization and title conventions.
- Lists, numbering, tables, and heading hierarchy.
- Date/time and numeric formats.
- Font coverage, line breaks, text direction, and glyph shaping.
- Accessibility of color, contrast, and diagram labels.

## Technical content that must remain stable

Do not localize or alter:
- Code, commands, code identifiers, API endpoints, file paths, environment variables, protocol fields, packet values, mathematical symbols, and standard notation.
- Product, project, library, and proper names unless an official localized name exists and is appropriate.
- Exact quotations, version strings, error messages, and source references.
- Numeric values, constraints, units, and causal relationships.

If a unit conversion or localized formatting is useful, retain the original value alongside the converted or reformatted value when ambiguity is possible.

## Diagram localization

- Translate titles, explanatory labels, legends, and captions into the requested language.
- Preserve canonical identifiers and protocol syntax.
- Use a font stack with coverage for every script in the diagram.
- Allow labels to expand; do not force translated text into source-language-sized boxes.
- Check wrapping, alignment, clipping, glyph rendering, arrows, connectors, and contrast.
- Keep terminology consistent with the prose and glossary.
- Re-render and inspect every localized diagram. Do not assume a translated label fits the original layout.

## Naturalness review

For every target language, check for:
- Literal translation and source-language word order.
- Unnatural collocations or register.
- Inconsistent loanword/transliteration choices.
- Overuse of filler transitions and generic summary phrases.
- Repetitive paragraph patterns.
- Slang or excessive informality inappropriate to the document.
- Overly formal or academic phrasing when a practical explanation is requested.

A phrase-list scan may help locate candidates, but decisions must be based on context. Never delete a technically meaningful phrase solely because it appears on a style checklist.
