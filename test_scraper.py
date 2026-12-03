import os
import scraper
H=open(os.path.join(os.path.dirname(__file__),"sample.html")).read()
def test_parse_count_and_fields():
    r=scraper.parse(H); assert len(r)==3
    assert r[0]["title"]=="USB-C Cable 1m" and r[0]["price_value"]==7.5 and r[0]["in_stock"]
    assert r[1]["in_stock"] is False
def test_parse_price():
    assert scraper.parse_price("$1,299.00")==1299.0 or scraper.parse_price("$1,299.00")==1299.00
    assert scraper.parse_price("n/a") is None
