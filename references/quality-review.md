# Seven-Dimension Quality Review

Run this review on the complete deliverable: prose, tables, diagrams, captions, glossary, and references. Apply language-specific mechanics according to the target language.

## 1. Accuracy

Check:
- Technical claims against the source, authoritative specifications, code, configuration, or runtime evidence where available.
- Algorithms, formulas, protocol behavior, architecture relationships, parameters, versions, units, and causal claims.
- Whether examples accurately represent the described mechanism.
- Whether a claim is current and within the stated version or deployment scope.

Separate a documentation error from a possible implementation defect. If evidence is unavailable, mark the claim unverified and state what evidence would be needed.

## 2. Completeness

Check:
- Required prerequisite concepts and dependencies.
- Important steps, inputs, outputs, state changes, assumptions, boundaries, and failure cases.
- Explanations for important figures, tables, abbreviations, and conclusions.
- Whether readers can achieve the stated learning or operational goal without unexplained gaps.

## 3. Consistency

Check:
- Canonical and localized terminology.
- Acronyms, product/component names, versions, values, units, and identifiers.
- Agreement between prose, tables, captions, diagrams, and glossary.
- Heading hierarchy, numbering, lists, and code formatting.
- Alignment across multiple language versions.

## 4. Readability

Check:
- Whether the structure follows a logical learning path.
- Sentence clarity, paragraph length, ambiguity, and unexplained abstraction.
- Whether analogies help without distorting the mechanism.
- Whether tables and diagrams reduce cognitive load.
- Whether the level of detail suits the intended reader.

## 5. Language mechanics

Check grammar, spelling, punctuation, capitalization, typography, spacing, transliteration, and formatting according to the target language and locale. Do not apply one language's conventions to another. Preserve syntax-sensitive punctuation in code, commands, URLs, mathematics, and protocol notation.

## 6. Generic or AI-like writing patterns

Look for:
- Empty filler and unsupported emphasis.
- Repetitive transitions and formulaic conclusions.
- Mechanical parallelism and repeated paragraph templates.
- Inflated claims, vague praise, and generic motivational statements.
- Literal translation, unnatural collocations, and redundant restatement.

Use phrase lists only as diagnostic aids. A phrase is not a defect by itself; evaluate whether it adds meaning in context.

## 7. Register and tone

Check whether the wording fits the audience, purpose, and requested formality. Remove unintended slang, chatty commands, stiff translationese, excessive academic formality, or marketing language. Keep the tone consistent across prose, headings, tables, and diagram labels.

## Finding severity

- **Critical — factual error:** A false or misleading statement could create a wrong mental model or cause an operational mistake.
- **Major — omission or inconsistency:** Missing prerequisites, steps, constraints, or contradictions materially affect understanding.
- **Minor — expression improvement:** Readability, language mechanics, tone, formatting, or diagram presentation can be improved without changing core facts.

## Review report

~~~markdown
# Review Report

## Summary
Document:
Target audience:
Output language:
Findings: N total (N critical, N major, N minor)

## Critical — factual errors
For each: location, issue, evidence, correction.

## Major — omissions or inconsistencies
For each: location, issue, impact, proposed correction.

## Minor — expression improvements
For each: location, issue, proposed revision.

## Strengths
List the strongest explanations, evidence links, examples, or diagrams.

## Remaining uncertainties
List claims that could not be verified and the evidence needed.
~~~

## Revision and recheck

By default, fix confirmed findings unless the user requests a report only. Preserve technical meaning and all relevant qualifiers. Recheck affected paragraphs, terminology, captions, diagrams, and parallel language versions. Never report a check as passed if it was not performed.
