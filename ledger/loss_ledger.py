#!/usr/bin/env python3
"""AI video loss ledger: track points per segment, kept vs discarded.
Local only, zero dependencies. Cost per usable second = total points / kept seconds."""
import argparse, json, sys
from pathlib import Path

def load(p):
    return json.loads(Path(p).read_text()) if Path(p).exists() else {"segments": []}

def report(data):
    segs = data["segments"]
    total = sum(s["points"] for s in segs)
    kept = [s for s in segs if s["status"] == "kept"]
    disc = [s for s in segs if s["status"] == "discarded"]
    kept_sec = sum(s["seconds"] for s in kept)
    disc_pts = sum(s["points"] for s in disc)
    return {
        "segments": len(segs), "kept": len(kept), "discarded": len(disc),
        "total_points": total, "discarded_points": disc_pts,
        "waste_rate": round(disc_pts / total, 3) if total else 0,
        "kept_seconds": kept_sec,
        "cost_per_usable_second": round(total / kept_sec, 2) if kept_sec else None,
        "nominal_points_per_second": round(total / sum(s["seconds"] for s in segs), 2) if segs else None,
    }

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("file"); a.add_argument("--name", required=True)
    a.add_argument("--seconds", type=float, required=True); a.add_argument("--points", type=float, required=True)
    a.add_argument("--status", choices=["kept", "discarded"], required=True)
    a.add_argument("--reason", default="")
    r = sub.add_parser("report"); r.add_argument("file")
    d = sub.add_parser("demo")
    args = ap.parse_args()
    if args.cmd == "demo":
        print(json.dumps(report(load(Path(__file__).with_name("sample-540.json"))), indent=2, ensure_ascii=False)); return
    data = load(args.file)
    if args.cmd == "add":
        data["segments"].append({"name": args.name, "seconds": args.seconds, "points": args.points,
                                  "status": args.status, "reason": args.reason})
        Path(args.file).write_text(json.dumps(data, indent=2, ensure_ascii=False))
    print(json.dumps(report(data), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
