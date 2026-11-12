---
layout: docs
lang: zh
title: Vocabulary accept
permalink: /torglink/zh/protocol/messages/vocab-accept/
doc_kind: messages
---
# 8. Vocabulary accept — ChatWire kind 0x08

**Vocabulary accept (ChatWireVocabAccept)**

Selects dictionaries for compressed text, or UNCOMPRESSED per language.
Accept text format: LANG:ver,hash|LANG2:UNCOMPRESSED
Source: ChatWireVocabAccept / EncodeVocabAccept.

![Vocabulary accept](/assets/img/docs/messages/08-vocab-accept.svg)

### Example (unencrypted)

```text
Logical AcceptText:
  RU:1,aabbccddeeff0011|EN:UNCOMPRESSED

Frame: S2P1 | 0x08 | u32 LE | UTF-8 AcceptText

Decoded: use RU dictionary v1; leave EN uncompressed
```

