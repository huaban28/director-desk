# Cost Estimator 成本估算

`cost = seconds × rate(resolution)` — estimate before every submit.

Reference rates (verify live before spending; prices change):

| Engine | 480P | 720P | 1080P | Notes |
|---|---|---|---|---|
| HappyWan (Alibaba Bailian) | ~$0.04/s | ~$0.08/s | ~$0.17/s | input+output video both billed |
| Qwen Create free tier | — | 30 credits / 5s | VIP | 30–80 free credits/day |
| Director Desk preview | $0 | $0 | $0 | storyboard slideshow |

Example: 60s film at 720P HappyWan = 60 × ~$0.08 = **~$5**.
Same film previewed free first: if the story fails the muted test,
you saved ~$5 and a regeneration cycle.
