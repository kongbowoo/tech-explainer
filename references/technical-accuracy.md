# Technical Accuracy Rules for Diagrams

## Evidence discipline
- Extract claims from the supplied source or verify them against authoritative specifications, official documentation, or reproducible tests when current behavior matters.
- Label facts, assumptions, illustrative examples, and unverified implementation details distinctly.
- Never invent endpoint paths, protocol versions, message fields, timing, connection counts, or product behavior.
- If evidence is insufficient, use qualified language and list what needs packet capture, source inspection, or version-specific validation.

## Sequence diagrams
- Distinguish DNS lookup, TCP connection, TLS handshake, HTTP request/response, HTTP stream, SSE events, and application-level tool execution.
- A TCP/TLS connection can carry multiple HTTP requests; do not equate connection count with request count.
- HTTP/2 multiplexes streams over a connection; HTTP/1.1 keep-alive reuse has different concurrency behavior.
- An SSE response is an HTTP response stream; do not label SSE as a separate TCP connection unless separately established.
- A model generation may use a streaming response, but do not assert that every product workflow always uses SSE without evidence.
- Mark local tool execution separately from remote model/API calls.
- Ensure request and response arrows point in the correct directions and sequence numbers follow actual order.

## Review
Cross-check all diagram labels, arrows, notes, and legends against the explanatory text. Technical review is separate from visual review.
