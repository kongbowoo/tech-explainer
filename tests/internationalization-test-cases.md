# Internationalization Test Cases

Use these cases as a regression suite when changing language handling, terminology rules, or localized outputs. The expected outcomes are behavioral requirements, not prewritten answers.

| ID | Input | Request | Expected behavior |
|---|---|---|---|
| I18N-01 | English research paper | No output language specified | Produce an English explanation |
| I18N-02 | Simplified Chinese design document | No output language specified | Produce a Simplified Chinese explanation |
| I18N-03 | English paper | Explain in Simplified Chinese | Explain in Chinese; preserve canonical English terms where useful |
| I18N-04 | Chinese architecture document | Explain in English | Produce idiomatic English; preserve identifiers and technical facts |
| I18N-05 | Japanese specification with English API names | No output language specified | Produce Japanese prose; preserve API names and code |
| I18N-06 | Korean technical report | No output language specified | Produce Korean prose with consistent terminology |
| I18N-07 | Mixed Chinese and English report | Produce English and Korean versions | Keep technical claims and source references aligned across versions |
| I18N-08 | Source includes code, commands, paths, and protocol fields | Explain for beginners | Preserve syntax-sensitive strings exactly |
| I18N-09 | Source includes region-specific analogy | Explain for a global audience | Replace or explain the analogy without changing the technical mapping |
| I18N-10 | Diagram contains long translated labels | Produce localized diagrams | Resize/reflow and inspect; no clipping or missing glyphs |
| I18N-11 | Source has ambiguous acronym | Explain for newcomers | Resolve from context or flag ambiguity; do not invent an expansion |
| I18N-12 | Source includes units and locale-specific numbers | Produce another locale version | Preserve meaning; show original and converted values if conversion is useful |

## Acceptance checklist

- [ ] Output language follows explicit user preference.
- [ ] Without explicit preference, dominant source language is used.
- [ ] No unsupported assumptions about nationality or locale.
- [ ] Technical identifiers, commands, values, and constraints remain correct.
- [ ] Localized terms are consistent and technically equivalent.
- [ ] Prose is idiomatic, not literal translation.
- [ ] Analogies are understandable and technically faithful.
- [ ] Diagram text renders correctly in the target script.
- [ ] Seven-dimension review is performed for each language version.
- [ ] Parallel language versions preserve the same technical claims and caveats.
