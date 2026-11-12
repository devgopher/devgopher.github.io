---
layout: docs
lang: fr
title: File
permalink: /torglink/fr/protocol/messages/file/
doc_kind: messages
---
# 3. File — ChatWire kind 0x03

**File (ChatWireFile)**

Inline file attachment with original file name (small files in-band).
Wire: S2P1 + 0x03 + mimeLen u16 LE + MIME + nameLen u16 LE + file name UTF-8
      + fileLen u32 LE + file bytes. File name is Path.GetFileName-normalized.
Source type: ChatWireFile / EncodeFile.

![File](/assets/img/docs/messages/03-file.svg)

### Example (unencrypted)

```text
Logical: fileName = "note.txt", mimeType = "text/plain", fileBytes = "hi"

Hex (unencrypted):
  53 32 50 31  03
  0A 00  74 65 78 74 2F 70 6C 61 69 6E   # mime "text/plain"
  08 00  6E 6F 74 65 2E 74 78 74         # name "note.txt"
  02 00 00 00  68 69                     # len=2, "hi"

Decoded: S2P1 | File | text/plain | note.txt | "hi"
```

