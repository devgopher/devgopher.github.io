---
layout: docs
lang: fr
title: Client to Server to Bot
permalink: /torglink/fr/protocol/encryption/client-server-bot/
doc_kind: encryption
---
# 9. Client to Server to Bot

E2E uses payload v1 only (no v2 session). Server is opaque relay with TLS+JWT.
Bot auth (cert fingerprint / bot secret) is separate from message E2E.

![Client to Server to Bot](/assets/img/docs/encryption/09-client-server-bot.svg)

### Diagram text

```text
VECTOR TEXT: 09-client-server-bot.svg
[Client] --payload v1 E2E--> [Server opaque] --v1 E2E--> [Bot]
transport on both hops: TLS + JWT (Scheme 6); no v2 session for bots
```

