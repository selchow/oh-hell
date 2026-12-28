# Overnight gradient diagnostics

Means across seeds 55 and 56, ten sampled PPO updates per seed in each window. Each sampled update covers 96 optimizer steps. Norms are measured before joint clipping at 0.5. Actor alone counts steps where its own norm exceeded 0.5. Scale is the fraction of gradient magnitude retained before Adam. PPO fraction measures policy ratios outside the clip range.

| Model | Window | Actor | Critic | Joint over | Actor alone over | Scale | PPO fraction | Actor weight change norm |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| [d1](../../checkpoints/v4-scorer-depth/d1/) | First 1M | 0.396 | 0.186 | 29.79% | 19.22% | 95.84% | 7.46% | 0.0202 |
| [d1](../../checkpoints/v4-scorer-depth/d1/) | Around 10M | 0.509 | 0.172 | 48.23% | 41.77% | 88.37% | 6.37% | 0.0111 |
| [d1](../../checkpoints/v4-scorer-depth/d1/) | Final 1M | 0.710 | 0.160 | 93.28% | 89.32% | 72.13% | 1.74% | 0.0026 |
| [d2](../../checkpoints/v4-scorer-depth/d2/) | First 1M | 0.412 | 0.184 | 33.65% | 22.81% | 94.99% | 8.42% | 0.0204 |
| [d2](../../checkpoints/v4-scorer-depth/d2/) | Around 10M | 0.528 | 0.172 | 51.46% | 44.48% | 86.74% | 7.27% | 0.0111 |
| [d2](../../checkpoints/v4-scorer-depth/d2/) | Final 1M | 0.745 | 0.160 | 93.44% | 89.95% | 69.82% | 2.01% | 0.0026 |
| [d3](../../checkpoints/v4-scorer-depth/d3/) | First 1M | 0.452 | 0.187 | 46.88% | 35.99% | 91.59% | 9.37% | 0.0206 |
| [d3](../../checkpoints/v4-scorer-depth/d3/) | Around 10M | 0.591 | 0.172 | 58.23% | 51.77% | 82.76% | 7.97% | 0.0111 |
| [d3](../../checkpoints/v4-scorer-depth/d3/) | Final 1M | 0.855 | 0.164 | 96.30% | 94.95% | 62.90% | 2.49% | 0.0026 |
| [d2w96](../../checkpoints/v4-scorer-compact/d2w96/) | First 1M | 0.394 | 0.189 | 29.95% | 19.58% | 95.62% | 7.37% | 0.0185 |
| [d2w96](../../checkpoints/v4-scorer-compact/d2w96/) | Around 10M | 0.573 | 0.169 | 57.81% | 50.62% | 84.05% | 6.64% | 0.0099 |
| [d2w96](../../checkpoints/v4-scorer-compact/d2w96/) | Final 1M | 0.768 | 0.164 | 95.16% | 92.19% | 68.10% | 1.98% | 0.0023 |
| [strategy2](../../checkpoints/v4-strategy-depth/strategy2/) | First 1M | 0.335 | 0.161 | 9.79% | 4.43% | 99.12% | 6.33% | 0.0192 |
| [strategy2](../../checkpoints/v4-strategy-depth/strategy2/) | Around 10M | 0.426 | 0.172 | 33.23% | 25.21% | 94.57% | 5.17% | 0.0106 |
| [strategy2](../../checkpoints/v4-strategy-depth/strategy2/) | Final 1M | 0.582 | 0.161 | 83.33% | 73.85% | 83.70% | 1.26% | 0.0025 |
