---
layout: docs
lang: ru
title: Client to Server transport (TLS + JWT)
permalink: /torglink/ru/protocol/encryption/client-server-tls/
doc_kind: encryption
---
# 6. Client to Server transport (TLS + JWT)

HTTPS/TLS with optional cert SHA-256 pin; Bearer JWT (HMAC-SHA256).
Server does not decrypt E2E chat bodies (opaque Base64 fields).

![Client to Server transport (TLS + JWT)](/assets/img/docs/encryption/06-client-server-tls.svg)

### Diagram text

```text
VECTOR TEXT: 06-client-server-tls.svg
[Client] --TLS+JWT--> [Messenger Server API]
server stores/forwards EncryptedDataBase64 opaque
```

