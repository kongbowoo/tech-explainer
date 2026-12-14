# Sequence Diagram Template

## Participants
| ID | Participant | Role | Local or remote |
|---|---|---|---|
| A | Client / CLI | User-side agent | Local |
| B | API endpoint | Remote service endpoint | Remote |
| C | Model service | Model processing | Remote / logical participant |

## Events
| Step | Sender → Receiver | Event | Layer | Evidence / caveat |
|---|---|---|---|---|
| 1 | Client → DNS resolver | Name resolution, if needed | DNS | Cache may avoid a query |
| 2 | Client ↔ Service | TCP establishment and TLS handshake, if new | Transport/security | Existing connections may be reused |
| 3 | Client → API | HTTPS request | HTTP | Include exact method/path only if verified |
| 4 | API → Client | Response or stream | HTTP/application | SSE is an HTTP response stream |
| 5 | Client | Local tool execution, if requested | Local process | Not an API call unless it contacts a remote service |
| 6 | Client → API | Subsequent model request, if needed | HTTP | May reuse an existing connection |

## Required notes
- Distinguish connection count from HTTP request count.
- Identify HTTP version only when observed or documented.
- Show SSE as a stream within an HTTP response, not as a separate transport connection by default.
- Mark optional events and cache-dependent DNS behavior.
