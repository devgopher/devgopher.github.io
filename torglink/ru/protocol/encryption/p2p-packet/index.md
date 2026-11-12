---
layout: docs
lang: ru
title: P2P symmetric packet (AES-CBC + HMAC)
permalink: /torglink/ru/protocol/encryption/p2p-packet/
doc_kind: encryption
---
# 2. P2P symmetric packet (AES-CBC + HMAC)

Shared by UDP / BLE / mesh after session establishment.
AES-128-CBC PKCS7, IV 16 RNG; HMAC-SHA256 truncated to 16; packet IV||CT||TAG <= 1024.
Transport prefix 0x02. Optional ChunkCodec before encrypt.
Sources: P2PSession.cs, ChunkCodec, MessageTransceiver.

![P2P symmetric packet (AES-CBC + HMAC)](/assets/img/docs/encryption/02-p2p-packet.svg)

### Diagram text

```text
VECTOR TEXT: 02-p2p-packet.svg
[plain (+chunk)] -> [AES-128-CBC + IV16] -> [HMAC-SHA256 tag16] -> [IV||CT||TAG<=1024] -> [0x02||packet]
decrypt: reverse order with constant-time tag check
```

