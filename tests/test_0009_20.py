from src.svc_0009_20 import Rec_0009_20, Proc_0009_20, report_0009_20
def test_total_0009_20():
    assert Rec_0009_20(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0009_20():
    r = Rec_0009_20(2, "b", qty=2, price_cents=500)
    assert Proc_0009_20().discount(r, 10) >= 0
def test_report_0009_20():
    recs = [Rec_0009_20(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0009" in report_0009_20(recs)
