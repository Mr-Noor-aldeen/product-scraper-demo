# Product Scraper (demo)

Small Python tool that pulls product name, price and stock status from an HTML page (URL or saved file) and outputs CSV or JSON. No dependencies, Python 3.9+.

## Use
    python scraper.py sample.html
    python scraper.py sample.html --format json --max-price 30
    python scraper.py https://example.com/page.html      # page must use the same markup, or adapt the parser

## Test
    pip install pytest && pytest -q

## Honest scope
Parses static HTML. The markup rules live in `ProductParser`, so each new site needs a small adapter. JavaScript-rendered or Shadow-DOM pages need a browser driver (Selenium), which is not part of this demo.
