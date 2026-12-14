# Workflow 五步流程

1. **Story 故事** — 60s, one location, 2–3 characters, one emotional
   question. Ending resolves; debate question must be tied to the story.
   故事先行，没好故事不生成。
2. **Storyboard 分镜** — 6–18 shots, one clear point per shot, large
   subtitles. 每镜一个信息点。
3. **Free preview 免费走通** — storyboard images as a slideshow with
   pan/zoom (ffmpeg `zoompan` or the demo player) + burned subtitles +
   optional local TTS narration. Cost: $0. Test muted on 5 people:
   if fewer than 4 can name the question, recut the story.
   静音给5个人看，4个说不出问题就重改故事。
4. **Estimate 估价** — per shot: seconds × model rate. See cost-estimator.md.
5. **Generate 生成** — cheapest fitting engine, shot by shot. Log every
   take. Changing shot N marks N..end for re-run; upstream stays.
   改第N镜，只重跑N镜之后。
