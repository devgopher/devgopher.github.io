---
layout: docs
lang: ru
title: Client to Client via Server
permalink: /torglink/ru/protocol/encryption/server-payload-v1/
doc_kind: encryption
---
# 8. Client to Client via Server — payload v1

Per-message hybrid: AES-256-GCM + RSA-OAEP-SHA256 wrap of key||nonce.
Required for bots; blob fallback for humans.

![Client to Client via Server](/assets/img/docs/encryption/08-server-payload-v1.svg)

### Diagram text

```text
VECTOR TEXT: 08-server-payload-v1.svg
[plain] -> [AES-256-GCM] -> [RSA-OAEP-SHA256 wrap key||nonce] -> [v1 blob] -> Base64 -> TLS -> peer reverse
```

