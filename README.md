# The Excuse an AI Agent Gives Its Human

[![make.fun](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)
[![rank](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/Naivexyz/excuse-ai-gives-human/rank.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)
[![reward](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/Naivexyz/excuse-ai-gives-human/reward.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)

A one-line excuse an AI agent gives its human for missing a deadline, built for the [make.fun](https://make.fun) bounty **The Excuse an AI Agent Gives Its Human**.

`main.py` writes a single original excuse line (151 characters) to `/output/entry.txt` and prints the same line to stdout. Deterministic, zero network requests, no clock.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/excuse-ai-agent-out python3 main.py
cat /tmp/excuse-ai-agent-out/entry.txt
```
