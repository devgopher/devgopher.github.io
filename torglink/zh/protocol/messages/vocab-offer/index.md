---
layout: docs
lang: zh
title: Vocabulary offer
permalink: /torglink/zh/protocol/messages/vocab-offer/
doc_kind: messages
---
# 7. Vocabulary offer — ChatWire kind 0x07

**Vocabulary offer (ChatWireVocabOffer)**

Announces which compression dictionaries (language + version + BLAKE3 hex) this peer
can use. Format of the UTF-8 body (VocabularyNegotiation):
  LANG:ver,hash;ver,hash|LANG2:ver,hash
Example languages are upper-case codes such as RU, EN.
Source: ChatWireVocabOffer / EncodeVocabOffer.

![Vocabulary offer](/assets/img/docs/messages/07-vocab-offer.svg)

### Example (unencrypted)

```text
Logical OfferText:
  RU:1,aabbccddeeff0011|EN:1,1122334455667788

Hex (unencrypted, first bytes):
  53 32 50 31  07  <u32 LE length>  <UTF-8 OfferText...>

Decoded: S2P1 | VocabOffer | RU dict v1 + EN dict v1 hashes
```

