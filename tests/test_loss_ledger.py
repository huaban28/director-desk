import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "ledger"))
from loss_ledger import report, load

def test_540_case():
    r = report(load(Path(__file__).parent.parent / "ledger/sample-540.json"))
    assert r["discarded_points"] == 540 and r["total_points"] == 660
    assert r["kept_seconds"] == 20 and r["cost_per_usable_second"] == 33.0
    assert r["waste_rate"] == round(540/660, 3)

def test_empty():
    assert report({"segments": []})["cost_per_usable_second"] is None

def test_demo_cli():
    out = subprocess.check_output([sys.executable, str(Path(__file__).parent.parent/"ledger/loss_ledger.py"), "demo"])
    assert json.loads(out)["discarded"] == 2
