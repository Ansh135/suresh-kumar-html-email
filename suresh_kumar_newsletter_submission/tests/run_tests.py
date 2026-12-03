"""Re-run the browser checks. Usage: pip install playwright && playwright install chromium && python tests/run_tests.py
Opens newsletter.html at 320/375/480/600/800/1440px, checks horizontal overflow, image loading and local links,
and writes screenshots to EVIDENCE/. Browser preview only - this is NOT an email-client test."""
import os, datetime
from playwright.sync_api import sync_playwright
base=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
url='file://'+base+'/newsletter.html'
links=['CTA_PAGES/overview.html','CTA_PAGES/cashflow.html','CTA_PAGES/operations.html','CTA_PAGES/planning.html']
os.makedirs(base+'/EVIDENCE',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); print('Browser: Chromium',b.version)
    for w in [320,375,480,600,800,1440]:
        pg=b.new_page(viewport={'width':w,'height':900}); pg.goto(url); pg.wait_for_load_state('load')
        d=pg.evaluate("()=>({s:document.documentElement.scrollWidth,c:document.documentElement.clientWidth,imgs:[...document.images].every(i=>i.complete&&i.naturalWidth>0)})")
        pg.screenshot(path=f'{base}/EVIDENCE/browser_{w}px.png',full_page=True)
        print(w,'PASS' if d['s']<=d['c'] and d['imgs'] else 'FAIL',d,datetime.datetime.now(datetime.timezone.utc).isoformat())
        pg.close()
    for l in links: print(l,'exists' if os.path.exists(f'{base}/{l}') else 'MISSING')
    b.close()
