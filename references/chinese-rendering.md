# Chinese Text Rendering Rules

## Non-negotiable rule
Do not ask an image-generation model to draw paragraphs of Chinese text, dense tables, API paths, or exact technical labels. Generate visual assets separately and overlay the text using a deterministic renderer.

## Font configuration
- Simplified Chinese default: Source Han Sans SC / Noto Sans CJK SC.
- Traditional Chinese default: Source Han Sans TC / Noto Sans CJK TC.
- Use a handwriting font only for short decorative headings; body text must use a legible CJK sans-serif.
- Always define a fallback stack. Confirm that every required glyph exists in the selected font.

## Content handling
- Keep each label concise. Move detailed explanations to a caption or accompanying document.
- Maintain a canonical text inventory before rendering. Copy labels from that inventory; do not retype them manually during layout.
- Preserve Latin identifiers exactly, including slash, underscore, punctuation, case, and version number (for example, `POST /v1/messages`, `HTTP/2`, `TLS 1.3`).
- Do not use OCR as the sole correctness check. Compare rendered labels against the source text inventory.
- Use Simplified and Traditional Chinese variants deliberately; do not mix glyph forms in one deliverable unless requested.

## Final inspection
Check for missing glyph boxes, incorrect glyph variants, punctuation substitution, broken line wrapping, dense strokes, text overlap, and clipping. Review the exported PNG/PDF, not only the source SVG.
