"""Small, dependency-free product scraper: URL or local HTML file -> CSV/JSON."""
import argparse, csv, json, sys, urllib.request
from html.parser import HTMLParser

class ProductParser(HTMLParser):
    """Reads <article class="product"> blocks with .title / .price / .stock children."""
    def __init__(self):
        super().__init__(); self.items=[]; self.cur=None; self.field=None
    def handle_starttag(self, tag, attrs):
        cls=(dict(attrs).get("class") or "").split()
        if tag=="article" and "product" in cls:
            self.cur={"title":"","price":"","in_stock":False}
        elif self.cur is not None:
            for f in ("title","price","stock"):
                if f in cls: self.field=f
    def handle_data(self, data):
        if self.cur is None or not self.field: return
        d=data.strip()
        if not d: return
        if self.field=="stock": self.cur["in_stock"]="in stock" in d.lower()
        else: self.cur[self.field]+=d
    def handle_endtag(self, tag):
        if tag in ("h2","span","p","div"): self.field=None
        if tag=="article" and self.cur is not None:
            self.items.append(self.cur); self.cur=None

def parse_price(s):
    digits="".join(c for c in s if c.isdigit() or c==".")
    return float(digits) if digits else None

def parse(html):
    p=ProductParser(); p.feed(html)
    return [{**i,"price_value":parse_price(i["price"])} for i in p.items]

def load(src):
    if src.startswith("http"):
        req=urllib.request.Request(src,headers={"User-Agent":"demo-scraper/1.0"})
        return urllib.request.urlopen(req,timeout=15).read().decode("utf-8","replace")
    return open(src,encoding="utf-8").read()

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source"); ap.add_argument("--format",choices=["csv","json"],default="csv")
    ap.add_argument("--max-price",type=float)
    a=ap.parse_args(argv)
    rows=parse(load(a.source))
    if a.max_price is not None:
        rows=[r for r in rows if r["price_value"] is not None and r["price_value"]<=a.max_price]
    if a.format=="json": json.dump(rows,sys.stdout,indent=2)
    else:
        w=csv.DictWriter(sys.stdout,fieldnames=["title","price","price_value","in_stock"]); w.writeheader(); w.writerows(rows)

if __name__=="__main__": main()
