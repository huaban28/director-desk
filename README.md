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
- `templates/prompt-pack.md` — copy-paste prompt pack per shot
- `templates/shotlist.md` — shot list template
- `samples/bingmeishi/` — sample project 《她每年来这家店，只点一杯双人份冰美式》, 6 shots

## Quick start

```bash
open demo/index.html   # or just double-click it
```

Edit the shot data in the demo, press ▶, watch the free walkthrough.
When the story reads clearly muted, estimate cost, then generate for real.

## 中文说明

AI 视频按秒收费。故事没讲清就生成，等于烧钱。导演台把顺序倒过来：
先写故事 → 免费低清分镜走通（分镜图+字幕+推拉摇移，零生成费）→
生成前算成本 → 生成日志全记录（提示词/模型/参考图/成本，只追加）→
最后才选最便宜的引擎逐镜生成。改一镜，只重跑下游。

## License

MIT. See [LICENSE](LICENSE).

## Paid pack hypothesis / 付费包假设（验证中，未开售）

Free forever: this repo — workflow, demo, templates, sample project,
[free chapter: 分段止损](docs/free-chapter-stop-loss.md),
[checklist sample](templates/pre-generation-checklist.md),
[per-second prompt sample](templates/per-second-prompt-sample.md).

Paid pack hypothesis: **AI Video Director's Toolkit — $15 one-time (USD only), merging Director Desk + ai-video-prompt-pack**
— three editable 9:16 production kits (emotional reversal, one-room mystery,
light sci-fi), per-second prompt templates, full 13-item pre-generation gate,
character-consistency sheets, segment cost calculator, real failure post-mortems.
Not for sale yet — validating demand first. Star/watch or open an issue
saying which kit you'd want; that counts as the signal.

免费版永远免费。付费包假设《AI视频导演工具包》$15 一次性（导演台+提示词包合并）（只收美金）：
三套可编辑竖屏制作包+逐秒模板+13项门禁+角色一致性表+失败复盘。
尚未开售，先验证需求——想要哪套，开 issue 说一声就是信号。

## Update Dec 13 2026
Storyboard images per shot, character sheets, pre-generation checklist gate (13 items, red block), 12 beats + 3 hero moments, realism checklist.

- `ledger/` — free loss ledger: points per segment kept/discarded, cost per usable second, 540-point case / 损耗账本


## Waitlist

Want launch/update news? [Join the waitlist](https://petalworks.pages.dev/waitlist/?product=director-toolkit&source=github-director-desk) — one welcome email, then only real news. No spam, unsubscribe anytime.
