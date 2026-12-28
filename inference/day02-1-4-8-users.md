# Day 2: what happens when 8 people ask one Mac mini at the same time?

Mac mini M5 Pro, 24 GB. Model: Qwen3 4B, 4-bit (Q4_K_M), served with llama.cpp.
Each pretend user asks a different question and gets up to 200 tokens back.

## Server with 4 seats (-np 4 -c 16384)

| Users | First word, fastest | First word, slowest | Speed per user | Total speed |
|---|---|---|---|---|
| 1 | 0.04 s | 0.04 s | 93 tok/s | 91 tok/s |
| 4 | 0.23 s | 0.23 s | 57 tok/s | 214 tok/s |
| 8 | 0.13 s | **3.76 s** | 57 tok/s | 221 tok/s |

## Server with 8 seats (-np 8 -c 32768)

| Users | First word, fastest | First word, slowest | Speed per user | Total speed |
|---|---|---|---|---|
| 1 | 0.04 s | 0.04 s | 93 tok/s | 92 tok/s |
| 4 | 0.14 s | 0.14 s | 57 tok/s | 221 tok/s |
| 8 | 0.27 s | **0.27 s** | 51 tok/s | **384 tok/s** |

Same machine, same model, same 8 users. Only the number of seats changed.

## What I learned

- Batching: the weights are read once for each word and shared by everyone.
- A queue slows the first word, not the typing.
- More seats need more memory, because every user has their own KV cache.

## Limits

One run each, short prompts, and all users start at the same moment.
