# Generation Log Format 生成日志格式

Append-only. Never edit a past row; add a new take. 只追加，不改旧行。

| take | shot | model | settings | refs | cost | status |
|---|---|---|---|---|---|---|
| 2026-12-12 22:56 | shot1 | HappyHorse 1.1 (Qwen Create) | 720P 9:16 5s text-only | none | 30 credits (free) | done — ok, less realistic than premium |

Fields:
- `take` — timestamp, unique per generation
- `shot` — shot id from the shotlist
- `model` — engine + version, exactly as billed
- `settings` — resolution / ratio / duration / mode
- `refs` — reference files used (image/video/audio), or `none`
- `cost` — credits or currency actually charged
- `status` — done / failed / rejected + one-line quality note

Replay rule: shotlist + prompts + this log must be enough to rebuild
the film on a different engine. 分镜+提示词+日志 = 可完整重演。
