---
layout: docs
lang: zh
title: Message types inside encrypted channels
permalink: /torglink/zh/protocol/encryption/message-types/
doc_kind: encryption
---
# 10. Message types inside encrypted channels

ChatWire magic S2P1 kinds 0x01-0x0A plus delivery ACK/NACK 0xAC/0xAD.
These are plaintext inputs to Schemes 2 / 7 / 8 / 9.
Source: ChatWireCodec.cs.

![Message types inside encrypted channels](/assets/img/docs/encryption/10-message-types.svg)

### Diagram text

```text
VECTOR TEXT: 10-message-types.svg
S2P1 kinds: 01 text, 02 image, 03 file, 04 offer, 05 control, 06 userinfo,
07/08 vocab, 09 compressed text, 0A session probe; plus ACK 0xAC / NACK 0xAD
All are plaintext inputs to Sch.2 (P2P) or Sch.7/8/9 (server/bot).
```

