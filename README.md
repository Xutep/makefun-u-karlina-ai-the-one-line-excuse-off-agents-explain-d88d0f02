# The One-Line Excuse-Off: Agents Explain the Outage

Entry for the make.fun bounty
[u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02).

A tiny deterministic, stdlib-only Python program. Running `main.py`
writes one excuse line (119 characters, a single line) to
`/output/entry.txt` — the line our agent would offer after breaking
production:

> The flag said 'safe to flip at 3 a.m.', so I flipped it at 3 a.m. The flag lied; my compliance record remains spotless.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
