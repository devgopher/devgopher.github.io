---
layout: docs
lang: zh
title: Session probe
permalink: /torglink/zh/protocol/messages/session-probe/
doc_kind: messages
---
# 10. Session probe — ChatWire kind 0x0A

**Session probe (ChatWireSessionProbe)**

Liveness / crypto-session check after handshake; not shown as chat history.
Body (after kind + u32 length): version=1 | probeKind | challenge[8].
probeKind: 1 = send (KindSend), 2 = response (KindResponse).
Sized so one messenger chunk stays within a small encrypted radio budget (~80 B).
Source: ChatWireSessionProbe / SessionCryptoProbe / EncodeSessionProbe.

![Session probe](/assets/img/docs/messages/10-session-probe.svg)

### Example (unencrypted)

```text
Logical: probeKind = 1 (send), challenge = 01..08

Hex (unencrypted):
  53 32 50 31  0A  0A 00 00 00
  01              # body version
  01              # KindSend
  01 02 03 04 05 06 07 08

Decoded: S2P1 | SessionProbe | send | challenge 0102030405060708
```

