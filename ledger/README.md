# AI 视频损耗账本 Loss Ledger（免费）

生成按秒收费，废片才是真成本。账本只记四样：每段秒数、点数、留用/废弃、废弃原因。
算出两个数：**废弃率**和**每可用秒成本**（总点数 ÷ 留用秒数）。

```bash
python3 ledger/loss_ledger.py demo
python3 ledger/loss_ledger.py add my.json --name seg1 --seconds 5 --points 30 --status kept
python3 ledger/loss_ledger.py add my.json --name seg2 --seconds 5 --points 30 --status discarded --reason "换脸"
python3 ledger/loss_ledger.py report my.json
```

## 540 分匿名案例

两次整片 45 秒各 270 分全废（一次一句话概括、一次总结代替批准稿），
之后改 5 秒分段、逐秒提示词，四段全留用。
名义 6 分/秒，真实每可用秒成本 = 660 ÷ 20 = **33 分/秒**，废弃率 82%。
分段的意义：坏一段只重跑 30 分，不烧整片 270 分。

本地运行，零依赖，不上传任何数据。
