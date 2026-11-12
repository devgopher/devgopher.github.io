---
layout: docs
lang: es
title: Delivery ACK
permalink: /torglink/es/protocol/messages/delivery-ack/
doc_kind: messages
---
# 12. Delivery ACK — messenger 0xAC

**Delivery ACK (DeliveryAckCodec)**

Messenger-internal receipt: the peer fully reassembled all chunks of a message.
Not a ChatWire kind; plaintext starts with marker 0xAC. Encrypted under the same
P2P session as chat (Scheme 2), then prefixed 0x02 on the wire.
Layout: 0xAC + messageId Guid (16 bytes, Guid.TryWriteBytes order). Total 17 bytes.

![Delivery ACK](/assets/img/docs/messages/12-delivery-ack.svg)

### Example (unencrypted)

```text
Logical: messageId Guid bytes as written by .NET Guid.TryWriteBytes

Hex (unencrypted messenger plaintext):
  AC  <16 Guid bytes>

Example pattern:
  AC 00 11 22 33 44 55 66 77 88 99 AA BB CC DD EE FF
  (illustrative Guid layout; use actual TryWriteBytes in implementations)

Decoded: ACK for messageId
```

