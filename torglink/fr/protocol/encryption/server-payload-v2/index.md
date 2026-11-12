---
layout: docs
lang: fr
title: Client to Client via Server
permalink: /torglink/fr/protocol/encryption/server-payload-v2/
doc_kind: encryption
---
# 7. Client to Client via Server — payload v2

Preferred human-peer path: AES-256-GCM session; RSA-OAEP-SHA256 once on establish.
Kinds: 1 establish, 2 data, 4 probe ack, 5 rekey. Then Scheme 6 transport.
Sources: MessengerServerPayloadCodec, ServerCipherSessionStore.

![Client to Client via Server](/assets/img/docs/encryption/07-server-payload-v2.svg)

### Diagram text

```text
VECTOR TEXT: 07-server-payload-v2.svg
establish: [ChatWire||probe] -> AES-256-GCM -> RSA-OAEP-SHA256(SessionId||key) -> v2 kind1 -> Base64 -> TLS
data: [ChatWire] -> AES-256-GCM -> v2 kind2 SessionId||nonce||CT||tag
```

