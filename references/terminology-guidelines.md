# Terminology Guidelines

## Goals

Terminology must be technically correct, stable throughout the document, and understandable to the intended reader. Translation is not a reason to replace a canonical technical concept with a near-synonym.

## Term record

For important concepts, track these fields as needed:

| Field | Meaning |
|---|---|
| Canonical term | Standard or source-language term used to identify the concept |
| Acronym | Standard abbreviation, if any |
| Localized term | Preferred equivalent in the target language |
| Definition | Precise technical meaning |
| Beginner explanation | Accessible explanation for the intended audience |
| Source location | Section, page, figure, table, or other verified locator |
| Notes | Ambiguities, competing translations, version-specific meaning |

A full record is useful during analysis; the final glossary can be shorter.

## Selection rules

1. Prefer terminology used by authoritative standards, specifications, project documentation, and established technical communities.
2. Preserve product names, project names, API names, protocol fields, code symbols, commands, and identifiers exactly.
3. Where multiple translations exist, select one and use it consistently. Mention an alternative only when readers are likely to encounter it.
4. Do not translate a term if doing so creates ambiguity or changes its technical scope.
5. Distinguish related concepts that are often conflated. For example, authentication is not authorization; throughput is not bandwidth; a process is not necessarily a thread.
6. Expand acronyms at first use when relevant to the reader. Do not invent expansions for ambiguous acronyms.
7. Keep capitalization and spelling of standard names as defined by their owners.
8. For terms whose meaning changes by version or context, state the applicable scope.

## Glossary quality

- Include important source terms and necessary terms introduced by the explanation.
- Include technical words appearing only in diagrams, captions, tables, or examples.
- Give each entry a concise definition in the output language.
- Avoid circular definitions and unexplained jargon.
- Do not turn the glossary into a second chapter.
- Ensure the same concept maps to the same localized term across all parallel language versions.

## Cross-language examples

| Canonical term | Simplified Chinese | Japanese | Korean |
|---|---|---|---|
| Load balancing | 负载均衡 | 負荷分散 | 로드 밸런싱 |
| Rate limiting | 速率限制 | レート制限 | 요청 속도 제한 |
| Memory leak | 内存泄漏 | メモリリーク | 메모리 누수 |
| Context window | 上下文窗口 | コンテキストウィンドウ | 컨텍스트 윈도우 |

These examples are starting points, not universal mandates. Follow authoritative terminology and the target audience's established usage.
