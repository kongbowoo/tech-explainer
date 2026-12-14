# Typography and Layout Rules

## Font roles
- Headings: optional expressive handwritten font, limited to short phrases.
- Body labels: highly legible sans-serif with confirmed glyph coverage.
- Code, endpoints, protocol fields, and numeric identifiers: monospace.
- Captions and footnotes: legible sans-serif, never below the minimum size required at the final display scale.

## Multilingual font selection
- Simplified Chinese: Source Han Sans SC or Noto Sans CJK SC.
- Traditional Chinese: Source Han Sans TC or Noto Sans CJK TC.
- Japanese: Source Han Sans JP or Noto Sans CJK JP.
- Korean: Noto Sans CJK KR or a suitable Korean system font.
- Latin and code: a clear sans-serif and a monospace family such as DejaVu Sans / DejaVu Sans Mono.
- For other scripts, select a font with verified glyph coverage; do not assume CJK fonts cover all scripts.

## Rendering requirements
- Specify font-family, font-size, font-weight, line-height, and fallback explicitly.
- Use real text elements in SVG/HTML/document rendering. Do not rasterize text through generative image synthesis when exact wording matters.
- Keep line length short. Break long explanations into callouts, numbered steps, or a legend.
- Preserve capitalization and punctuation in code, paths, APIs, versions, and protocol fields.
- Check font fallback on the actual rendering machine; embedding fonts may be required for portable output.
- Inspect at 100% size and at the intended presentation size. Verify glyphs, spacing, wrapping, contrast, clipping, and overlap.
