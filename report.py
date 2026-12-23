#!/usr/bin/env python3
"""Sales CSV -> KPI summary + standalone HTML report (inline SVG charts, no deps).
Self-made portfolio project. Sample data is synthetic."""
import argparse, csv, html, json, sys
from collections import defaultdict
from pathlib import Path

def summarise(rows):
    total=0.0; orders=0; by_product=defaultdict(float); by_region=defaultdict(float)
    for r in rows:
        try: amount=float(r["quantity"])*float(r["unit_price"])
        except (KeyError,ValueError): continue
        total+=amount; orders+=1
        by_product[r.get("product","?").strip()]+=amount
        by_region[r.get("region","?").strip()]+=amount
    return {"total_revenue":round(total,2),"orders":orders,
            "average_order":round(total/orders,2) if orders else 0,
            "by_product":dict(sorted(by_product.items(),key=lambda x:-x[1])),
            "by_region":dict(sorted(by_region.items(),key=lambda x:-x[1]))}

def bar_chart(data,title):
    if not data: return f"<h2>{html.escape(title)}</h2><p>No data.</p>"
    mx=max(data.values()); bars=""
    for k,v in data.items():
        w=int(420*v/mx) if mx else 0
        bars+=f'<div class="row"><span>{html.escape(k)}</span><svg width="430" height="18"><rect width="{w}" height="18" fill="#2563eb"/></svg><b>{v:,.2f}</b></div>'
    return f"<h2>{html.escape(title)}</h2>{bars}"

def render_html(s):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Sales Report (sample data)</title><style>
body{{font-family:system-ui,sans-serif;max-width:820px;margin:40px auto;padding:0 20px;color:#111}}
.kpis{{display:flex;gap:16px}}.kpi{{background:#eff6ff;border-radius:12px;padding:16px;flex:1}}
.kpi b{{font-size:28px;display:block}}.row{{display:flex;align-items:center;gap:10px;margin:6px 0}}
.row span{{width:140px}}</style></head><body>
<h1>Sales Report</h1><p>Self-made sample report — synthetic data only.</p>
<div class="kpis"><div class="kpi">Total revenue<b>{s['total_revenue']:,.2f}</b></div>
<div class="kpi">Orders<b>{s['orders']}</b></div>
<div class="kpi">Average order<b>{s['average_order']:,.2f}</b></div></div>
{bar_chart(s['by_product'],'Revenue by product')}{bar_chart(s['by_region'],'Revenue by region')}
</body></html>"""

def main(argv=None):
    p=argparse.ArgumentParser(); p.add_argument("input")
    p.add_argument("-o","--output",default="report.html"); p.add_argument("--json",default="summary.json")
    a=p.parse_args(argv)
    with open(a.input,newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
    s=summarise(rows)
    Path(a.output).write_text(render_html(s),encoding="utf-8")
    Path(a.json).write_text(json.dumps(s,indent=2),encoding="utf-8")
    print(f"Revenue {s['total_revenue']:,.2f} | orders {s['orders']} | avg {s['average_order']:,.2f}")
    return 0
if __name__=="__main__": sys.exit(main())
