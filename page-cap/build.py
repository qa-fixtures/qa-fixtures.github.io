"""Generate the Kvernstad Aggregates AS fixture site: 1100 short, distinct
site-level sustainability pages under 11 regional hubs, so a Full cook's
collecting session has more than 1000 relevant pages to capture."""
import random
from pathlib import Path

ROOT = Path(__file__).parent / "kvernstad-aggregates"
BASE = "https://qa-fixtures.github.io/page-cap/kvernstad-aggregates/"
COMPANY = "Kvernstad Aggregates AS"
REGIONS = ["Agder", "Rogaland", "Vestland", "Møre og Romsdal", "Trøndelag", "Nordland",
           "Troms", "Finnmark", "Innlandet", "Viken", "Vestfold og Telemark"]
KINDS = ["granite quarry", "gravel pit", "crushing plant", "sand terminal", "asphalt plant"]
PER_REGION = 100
rng = random.Random(16087)

def page(title, body):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title></head>
<body><header><a href="{BASE}">{COMPANY}</a> · <a href="{BASE}sustainability/">Sustainability</a></header>
<main><h1>{title}</h1>
{body}
</main><footer>© 2026 {COMPANY}, Kvernstad, Norway. Fictional company for software testing.</footer></body></html>
"""

def write(rel, html):
    target = ROOT / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")

urls = [BASE, BASE + "sustainability/"]
hub_links = []
for region_index, region in enumerate(REGIONS, start=1):
    slug = f"region-{region_index:02d}"
    site_links = []
    for site_index in range(1, PER_REGION + 1):
        number = (region_index - 1) * PER_REGION + site_index
        kind = KINDS[number % len(KINDS)]
        name = f"{region} {kind} no. {site_index}"
        rel = f"sustainability/sites/site-{number:04d}.html"
        scope1 = rng.randint(120, 9800)
        water = rng.randint(4, 900)
        restored = rng.randint(0, 42)
        trir = round(rng.uniform(0.0, 6.5), 2)
        complaints = rng.randint(0, 9)
        body = f"""<p>This page reports the 2025 environmental and social performance of the {name} (site {number:04d}) operated by {COMPANY} in {region}.</p>
<ul>
<li>Scope 1 greenhouse gas emissions: {scope1} tonnes CO2e</li>
<li>Fresh water withdrawn: {water} thousand cubic metres</li>
<li>Land restored to native vegetation: {restored} hectares</li>
<li>Total recordable injury rate: {trir} per 200,000 hours worked</li>
<li>Community complaints about dust and noise: {complaints}, each answered within 10 working days</li>
</ul>
<p>The site operates under the group environmental policy and the ISO 14001 management system; its permit is reviewed yearly by the county governor of {region}.</p>"""
        write(rel, page(f"Site sustainability data: {name} (site {number:04d})", body))
        site_links.append(f'<li><a href="{BASE}{rel}">{name} (site {number:04d})</a></li>')
        urls.append(BASE + rel)
    write(f"sustainability/{slug}.html", page(
        f"Sustainability data by site: {region}",
        f"<p>{COMPANY} publishes the environmental and safety data of each of its {PER_REGION} sites in {region}. Every site page below is part of the group sustainability disclosure.</p>\n<ul>\n" + "\n".join(site_links) + "\n</ul>"))
    hub_links.append(f'<li><a href="{BASE}sustainability/{slug}.html">{region}: data of {PER_REGION} sites</a></li>')
    urls.append(f"{BASE}sustainability/{slug}.html")

write("sustainability/index.html", page(
    f"Sustainability at {COMPANY}",
    f"<p>{COMPANY} discloses its sustainability performance site by site: every quarry, pit, plant and terminal has its own page of environmental and safety data, {len(REGIONS) * PER_REGION} site pages in all. These pages are the group's sustainability report; there is no separate PDF.</p>\n<ul>\n" + "\n".join(hub_links) + "\n</ul>"))
write("index.html", page(
    COMPANY,
    f'<p>{COMPANY} produces crushed rock, gravel and sand from {len(REGIONS) * PER_REGION} sites across Norway.</p>\n<p><a href="{BASE}sustainability/">Sustainability: environmental and safety data for every site</a></p>'))
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(f"<url><loc>{url}</loc></url>" for url in urls) + "\n</urlset>\n", encoding="utf-8")
print(len(urls), "urls")
