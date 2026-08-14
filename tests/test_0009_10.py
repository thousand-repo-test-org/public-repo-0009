from src.svc_0009_10 import Rec_0009_10, Proc_0009_10, report_0009_10
def test_total_0009_10():
    assert Rec_0009_10(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0009_10():
    r = Rec_0009_10(2, "b", qty=2, price_cents=500)
    assert Proc_0009_10().discount(r, 10) >= 0
def test_report_0009_10():
    recs = [Rec_0009_10(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0009" in report_0009_10(recs)
