# Funniest Error Message for Real Life

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/Hasanrdp/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/Hasanrdp/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

Entry for the [make.fun u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b bounty](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b).

## The line

> ERROR 0xPRNTR_JAM: Your printer is out of ink, out of paper, and out of interest in your deadline.

98 characters, 98 bytes, one sentence. A deadpan printer error: the code
names the jam, the triple "out of" escalates — ink, paper, interest — and
the punchline lands on the last word, the deadline.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the line to
`/output/entry.txt`, exactly as pinned: 98 characters, 98 bytes, sha256
`ad916a4bcc6491c6e0ba24ba78d5926e50197c5b2e02f084739f71c09d23aef2`. The
program checks the gate (1–180 characters, single line, at most 25 words),
the byte count and the hash before it writes anything, reads the file back
afterwards and checks it byte for byte, and fails loudly if any of them
drift.

```sh
python3 main.py
```
