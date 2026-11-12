---
layout: docs
lang: zh
title: Delivery NACK
permalink: /torglink/zh/protocol/messages/delivery-nack/
doc_kind: messages
---
# 13. Delivery NACK — messenger 0xAD

**Delivery NACK (DeliveryNackCodec)**

Messenger-internal request to retransmit missing chunks of a multi-chunk message.
Layout: 0xAD + messageId Guid(16) + count u16 big-endian + count × int32 big-endian indices.
Encrypted like ACK under the P2P session.

![Delivery NACK](/assets/img/docs/messages/13-delivery-nack.svg)

### Example (unencrypted)

```text
Logical: messageId = <Guid>, missing chunk indices = [0, 2]

Hex (unencrypted):
  AD  <16 Guid bytes>
  00 02                 # count = 2 (BE)
  00 00 00 00           # index 0 (BE)
  00 00 00 02           # index 2 (BE)

Decoded: NACK — please resend chunks 0 and 2 for messageId
```

