from src.svc_0009_01 import Rec_0009_01, Proc_0009_01, report_0009_01
def test_total_0009_01():
    assert Rec_0009_01(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0009_01():
    r = Rec_0009_01(2, "b", qty=2, price_cents=500)
    assert Proc_0009_01().discount(r, 10) >= 0
def test_report_0009_01():
    recs = [Rec_0009_01(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0009" in report_0009_01(recs)
