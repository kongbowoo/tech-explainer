# Technical Illustration Quality Gates

All mandatory gates must pass before an illustration is marked ready.

| Gate | Required check | Evidence |
|---|---|---|
| QG-01 Content accuracy | Claims match sources or are marked as assumptions | Source/verification notes |
| QG-02 Text accuracy | All labels match the canonical text inventory | Text diff or manual comparison |
| QG-03 Typography | Fonts cover all glyphs; identifiers preserve exact spelling | Font check and visual inspection |
| QG-04 Diagram logic | Nodes, arrows, directions, sequence, and legend are correct | Technical review |
| QG-05 Layout | No clipping, overlap, collisions, or unreadable text | Inspect final export |
| QG-06 Export | Requested format, dimensions, and color/contrast are correct | File metadata and open test |
| QG-07 Reproducibility | Editable source, assets, and renderer requirements are retained when requested | Bundle inspection |

## Severity
- **Blocker:** factual error, wrong arrow direction, corrupted identifier, missing glyph, clipped essential content, or unreadable label.
- **Major:** ambiguous relationship, inconsistent terminology, weak contrast, or incomplete legend.
- **Minor:** decorative alignment or nonessential spacing issue.

## QA report
Record:
- Output filename, format, and dimensions.
- Font families used and any fallback.
- Automated checks actually run.
- Manual technical and visual checks completed.
- Remaining assumptions or limitations.
- Pass/fail status for each gate.

Do not claim that OCR, font coverage, or semantic correctness was automatically validated unless a tool actually performed that check.
