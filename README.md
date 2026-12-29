# local-ai-lab

Running, shrinking and serving AI models on one Mac mini, and measuring what happens.
I am learning this in public. Every number here comes from my own machine.

**Machine:** Mac mini M5 Pro, 24 GB

## Results so far

| Day | Question | Answer |
|---|---|---|
| 1 | Does a smaller 4-bit model run faster than 8-bit? | Yes, 1.8x: 62.5 vs 34.8 tokens/s (Qwen3 8B). [Details](quant/day01-4bit-vs-8bit.md) |
| 2 | Can one Mac mini answer 8 people at once? | Yes: 384 tokens/s in total, first word in 0.27 s (Qwen3 4B). [Details](inference/day02-1-4-8-users.md) |
| 3 | Can it run by itself and reach my phone safely? | Yes: it restarts after a crash, and no port is open to the internet. [Details](inference/day03-always-on.md) |

## Tools

llama.cpp, MLX, Ollama, Python

These are small tests, mostly one run each. Treat them as notes, not as official benchmarks.
