# Qwen3 8B: 4-bit vs 8-bit

Mac mini M5 Pro, 24 GB, MLX

| Version | Tokens per second | Peak memory |
|---|---|---|
| 4-bit | 62.5 | 4.7 GB |
| 8-bit | 34.8 | 8.8 GB |

4-bit is 1.8 times faster and uses about half the memory.
One run each, about 300 tokens. The 4-bit run had thinking on, the 8-bit run had it off.
