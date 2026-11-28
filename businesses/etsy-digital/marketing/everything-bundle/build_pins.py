"""Everything Bundle Pinterest pins (Marketer, 2026-11-28). Drafts only, nothing posted.
6 pins, 1000x1500: 5 for the $49 Everything Bundle + 1 for Pro (use only if Stephen OKs the Client Setup License).
Screens are the same crops of QA-passed listing images that build_images.py uses (no new numbers). No price on any image.
Run: python3 build_pins.py  -> pins/*.png
"""
import html, pathlib
from playwright.sync_api import sync_playwright
import build_images as bi

OUT = bi.HERE / "pins"; OUT.mkdir(exist_ok=True)
QUOTE = "pressure-washing-business-manager/images/3_quote.png"
DASH = "lawn-care-business-manager/images/2_dashboard.png"
INV = "handyman-business-manager/images/6_invoice.png"

def crop(rel, box, w, *more):
    """A zoomed crop of a listing image (same boxes as ../organic-pins/build_pins.py) on a white card."""
    import base64, io
    from PIL import Image
    src = Image.open(bi.P / rel).convert("RGB"); parts = [src.crop(b) for b in (box,) + more]
    im = Image.new("RGB", (max(p.width for p in parts), sum(p.height for p in parts) + 20 * (len(parts) - 1)), "white"); y = 0
    for p in parts: im.paste(p, (0, y)); y += p.height + 20
    buf = io.BytesIO(); im.save(buf, "PNG")
    u = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    return f'<div style="background:#fff;border-radius:18px;padding:18px;box-shadow:0 18px 50px rgba(20,30,40,.2)"><img src="{u}" style="display:block;width:{w}px"></div>'

QBOX = (1020, 645, 1770, 1218)   # "Your quote" panel
DBOX = ((90, 470, 990, 586), (90, 610, 1066, 655), (90, 870, 1066, 1215))  # 2 KPIs, table header, Jun-Dec + total
IBOX = (500, 570, 1500, 1170)  # invoice body

def shot(rel, w, extra=""):  # bi.shot positions absolutely; here it sits in the flow
    return bi.shot(rel, w, "position:relative;" + extra)

def page(kicker, head, sub, body, tier="everything", foot=None):
    T = bi.TIERS[tier]
    css = bi.BASE % dict(ink=T["ink"], bg=T["bg"], gold=T["gold"] or T["ink"])
    acc = "#" + (T["gold"] or "2F8F4E")
    foot = foot or f"{T['name']}<br><small>{T['n']} spreadsheets in one download</small>"
    return f"""<style>{css}body{{width:1000px;height:1500px;padding:76px 60px 0;display:flex;flex-direction:column}}
.k{{font-size:28px;font-weight:700;color:{acc};text-transform:uppercase;letter-spacing:2px}}
h1{{font-size:76px;line-height:1.04;font-weight:800;letter-spacing:-1.5px;margin-top:20px}}
.s{{font-size:33px;line-height:1.3;font-weight:500;opacity:.85;margin-top:24px}}
.b{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px}}
.row{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}}
.f{{height:170px;margin:0 -60px;background:#{T['ink']};color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 60px}}
.f b{{font-size:36px;font-weight:800;line-height:1.15}}.f small{{font-size:24px;font-weight:500;opacity:.85}}.f span{{font-size:26px;text-align:right;line-height:1.35;opacity:.92}}
.pair{{background:#fff;border-radius:16px;padding:26px 32px;font-size:35px;font-weight:700;white-space:nowrap;box-shadow:0 8px 24px rgba(20,30,40,.12);width:860px}}
.pair i{{font-style:normal;opacity:.45;margin:0 12px}}
table{{width:880px;border-collapse:collapse;font-size:27px;background:rgba(255,255,255,.7);border-radius:16px}}
td{{padding:11px 18px;border-bottom:2px solid rgba(0,0,0,.06)}}td:first-child{{font-weight:700;white-space:nowrap}}
.dot{{display:inline-block;width:20px;height:20px;border-radius:6px;margin-right:14px;vertical-align:-2px}}</style>
<div class=k>{kicker}</div><h1>{head}</h1><div class=s>{sub}</div><div class=b>{body}</div>
<div class=f><b>{foot}</b><span>Google Sheets &amp; Excel<br>Instant download</span></div>"""

def chip(n, a, size=24):
    return f'<div class=chip style="background:#{a};font-size:{size}px;padding:10px 16px">{html.escape(n)}</div>'

A = {n: a for n, a, _ in bi.TRADES}
def pair(x, y):
    return f'<div class=pair><span style="color:#{A[x]}">{x}</span><i>+</i><span style="color:#{A[y]}">{y}</span></div>'

rows = "".join(f'<tr><td><span class=dot style="background:#{a}"></span>{html.escape(n)}</td><td>{html.escape(b)}</td></tr>'
               for n, a, b in bi.TRADES)
rows += '<tr><td>+ 2 Pricing Calculators</td><td>Pressure Washing · House Cleaning</td></tr>'
all_chips = "".join(chip(n, a, 22) for n, a, _ in bi.TRADES)

PINS = [
 ("1_pricing", page("Service business pricing", "How much should you charge for the job?",
   "10 trades, each priced its own way. See price, hours and profit before you say yes.",
   crop(QUOTE, QBOX, 640) + f'<div class=row>{all_chips}</div>')),
 ("2_more-than-one-service", page("Run more than one service?", "One download for every service you offer",
   "Business Managers for 10 trades plus 2 Pricing Calculators. Open only the ones you run.",
   pair("Lawn Care", "Snow Removal") + pair("Cleaning", "Window Cleaning") + pair("Pool Service", "Handyman")
   + pair("Pressure Washing", "Auto Detailing") + pair("Carpet Cleaning", "Pet Sitting & Dog Walking"))),
 ("3_new-year-numbers", page("New year planning", "Start the year knowing your real numbers",
   "Monthly revenue, profit, unpaid invoices and a tax set-aside estimate, filled in from your jobs.",
   crop(DASH, DBOX[0], 820, *DBOX[1:]))),
 ("4_whats-inside", page("What's inside", "12 service business spreadsheets",
   "Each Business Manager has quotes, clients, jobs, invoices, expenses and a profit dashboard.",
   f"<table>{rows}</table>")),
 ("5_invoices", page("Invoice templates", "Invoices that fill themselves in, for 10 trades",
   "Type a Job ID and the invoice pulls the client, job and total. Print or save as PDF.",
   crop(INV, IBOX, 820))),
 ("pro_1_client-setup", page("For virtual assistants &amp; bookkeepers", "Set up service businesses for your clients",
   "13 spreadsheets plus a license to set them up for up to 10 client businesses.",
   crop(QUOTE, QBOX, 600) + f'<div class=row>{all_chips}{chip("Airbnb Host", "D35400", 22)}</div>', tier="pro",
   foot="Everything Bundle Pro<br><small>13 spreadsheets + Client Setup License</small>")),
]

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1000, "height": 1500})
        for name, doc in PINS:
            pg.set_content(doc); pg.wait_for_timeout(200)
            over = pg.evaluate("document.body.scrollHeight > 1500")
            pg.screenshot(path=str(OUT / f"everything_{name}.png")); print("wrote", name, "OVERFLOW" if over else "")
        b.close()
