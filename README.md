# Director Desk 导演台

**Free storyboard walkthrough before you pay for AI video generation.**
**先免费走通分镜，再付费生成 AI 视频。**

AI video models charge per second. A 60-second film regenerated three times
because the story was unclear is money burned. Director Desk flips the order:

1. **Story first** — one clear emotional question, a debate question tied to it.
2. **Free low-res preview** — storyboard images + subtitles + pan/zoom
   slideshow. Zero generation cost. If a viewer can't follow it muted,
   the story isn't ready.
3. **Cost estimate before generation** — know the price per shot, per model,
   before you click submit.
4. **Generation log** — every take records prompt / model / refs / cost /
   status, append-only. Replay any film, re-run only downstream shots.
5. **Then generate** — pick the cheapest engine that fits (HappyWan, Wan,
   Kling, Veo, Sora…), one shot at a time.

## Why

Platform editors lock you to one model and charge per second from the first
click. Director Desk is model-neutral: validate free, generate paid, keep
the full record.

## What's here

- `demo/index.html` — static demo, open in any browser, no API keys, no paid APIs
- `docs/workflow.md` — the 5-step workflow / 五步流程
- `docs/generation-log-format.md` — append-only log format
- `docs/cost-estimator.md` — per-second pricing model + table
- `docs/realism.md` — per-shot realism checklist and cheapest-first fixes
- `templates/prompt-pack.md` — copy-paste prompt pack per shot
- `templates/shotlist.md` — shot list template
- `samples/bingmeishi/` — sample project 《她每年来这家店，只点一杯双人份冰美式》, 6 shots

## Quick start

```bash
open demo/index.html   # or just double-click it
```

Edit the shot data in the demo, press ▶, watch the free walkthrough.
When the story reads clearly muted, estimate cost, then generate for real.

## Update — Dec 13, 2026: storyboard checklist gate

Paid generation now has a hard gate. The storyboard must pass every box
below in the free walkthrough before any shot is sent to a paid model.
One unchecked box means fix the storyboard, not the prompt.

- [ ] The story fits in one sentence, with one clear emotional question.
- [ ] 6–18 shots, one clear point per shot, no shot doing two jobs.
- [ ] The free preview reads clearly muted, start to finish, with no gaps.
- [ ] At least 4 of 5 first-time viewers can name the question the film asks.
- [ ] Subtitles are legible at phone size and never cover faces or key action.
- [ ] Character and location references are locked and reused for every shot.
- [ ] Every shot still passes the realism checklist in [docs/realism.md](docs/realism.md).
- [ ] Cost is estimated per shot and in total, and the total is approved before submit.

If a box fails, the fix stays in the free stage: rewrite, restage, or cut
the shot. Only a storyboard that passes the whole gate earns paid
seconds. Log the gate result with the generation log, including any box
that was waived and why.

## 中文说明

AI 视频按秒收费。故事没讲清就生成，等于烧钱。导演台把顺序倒过来：
先写故事 → 免费低清分镜走通（分镜图+字幕+推拉摇移，零生成费）→
生成前算成本 → 生成日志全记录（提示词/模型/参考图/成本，只追加）→
最后才选最便宜的引擎逐镜生成。改一镜，只重跑下游。

## License

MIT. See [LICENSE](LICENSE).
