---
layout: docs
lang: zh
title: Legacy UTF-8 text (no S2P1 magic)
permalink: /torglink/zh/protocol/messages/legacy-utf8/
doc_kind: messages
---
# 11. Legacy UTF-8 text (no S2P1 magic)

**Legacy plaintext UTF-8**

Older peers may send chat text without the S2P1 frame. If ChatWireCodec.TryParse fails
and the payload does not look like a framed wire, the messenger treats the bytes as UTF-8 text.
Still carried inside the encrypted P2P/server envelope; only the application framing is absent.

![Legacy UTF-8 text (no S2P1 magic)](/assets/img/docs/messages/11-legacy-utf8.svg)

### Example (unencrypted)

```text
Logical: "Hello"

Hex (unencrypted application payload):
  48 65 6C 6C 6F

Decoded: UTF-8 "Hello" (no S2P1 / kind byte)
```

