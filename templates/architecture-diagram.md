# Architecture Diagram Template

## Layers
1. User / local CLI / application.
2. Local orchestration and tool execution.
3. Network transport: DNS, TCP, TLS.
4. HTTP/API endpoints and streams.
5. Remote service and model processing.

## Component inventory
| Component | Responsibility | Boundary | Observable evidence |
|---|---|---|---|
| Client | Input, orchestration, local tools | Local | Process/network telemetry |
| API endpoint | Accepts requests | Network service | DNS, SNI, destination, HTTP metadata if visible |
| Model service | Generates response | Remote service | Usually inferred from API response, not directly visible in encrypted traffic |

## Diagram rules
- Draw trust and process boundaries explicitly.
- Label local versus remote execution.
- Avoid implying that a logical service component is a separate network connection.
- Use exact endpoint names only when verified for the product version and authentication mode.
