"""Nordhavn Ceramics AS: one fictional company site that carries every page
shape the full-cook round needs. Run with REVISION=1 for the first
collection and REVISION=2 before the second one: revision 2 edits the
community page and changes the bytes of the dated annual report."""
import os
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

REVISION = int(os.environ.get("REVISION", "1"))
# Page addresses are also written out as text: read-page drops link addresses and short link-only lines.
ROOT = Path(__file__).parent / "nordhavn-ceramics"
BASE = "https://qa-fixtures.github.io/fullcook-round/nordhavn-ceramics/"
CO = "Nordhavn Ceramics AS"

def page(title, body, lang="en", with_title=True, head_extra=""):
    title_tag = f"<title>{title}</title>" if with_title else ""
    heading = f"<h1>{title}</h1>" if with_title else ""
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">{title_tag}{head_extra}</head>
<body><header><a href="{BASE}">{CO}</a> · <a href="{BASE}sustainability/">Sustainability</a> · <a href="{BASE}careers.html">Careers</a> · <a href="{BASE}news/">News</a> · <a href="{BASE}cookie-policy.html">Cookies</a> · <a href="{BASE}site-map.html">Site map</a></header>
<main>{heading}
{body}
</main><footer>{CO}, Nordhavn, Norway. Fictional company for software testing.</footer></body></html>
"""

def write(rel, text):
    target = ROOT / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")

def pdf(rel, title, lines):
    target = ROOT / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    pdf_canvas = canvas.Canvas(str(target), pagesize=A4, invariant=1)
    pdf_canvas.setTitle(title)
    pdf_canvas.setAuthor("")
    pdf_canvas.setCreator("")
    pdf_canvas.setProducer("")
    pdf_canvas.setSubject("")
    y = 800
    pdf_canvas.setFont("Helvetica-Bold", 14); pdf_canvas.drawString(50, y, title); y -= 30
    pdf_canvas.setFont("Helvetica", 10)
    for line in lines:
        pdf_canvas.drawString(50, y, line); y -= 16
    pdf_canvas.save()

WATER = [
    "Nordhavn Ceramics AS withdrew 412 thousand cubic metres of fresh water from the Nordhavn river.",
    "Kiln cooling water is recirculated three times before it is treated and returned.",
    "Discharged water met every permit limit for suspended solids and fluoride in all twelve months.",
    "The water stewardship plan targets a 20 percent cut in withdrawal per tonne of tiles.",
]
CLIMATE = ("<p>Nordhavn Ceramics AS fires its tile kilns with biogas from the regional landfill and has cut Scope 1 emissions to 18,400 tonnes CO2e.</p>"
           "<p>Our climate transition plan replaces the last two natural-gas kilns with electric roller kilns, cutting Scope 1 emissions by a further 9,100 tonnes CO2e.</p>"
           "<p>Scope 2 emissions are 2,300 tonnes CO2e under the market-based method, all electricity being certified hydropower.</p>")

# Substantive ESG pages
write("sustainability/climate.html", page("Climate and energy at Nordhavn Ceramics", CLIMATE))
write("sustainability/climate-print.html", page("Climate and energy at Nordhavn Ceramics (print view)", CLIMATE))
write("sustainability/water-report.html", page("Water stewardship report", "<p>" + "</p><p>".join(WATER) + "</p><p>The same report is available as a <a href='" + BASE + "reports/nordhavn-water-stewardship-report-2025.pdf'>PDF</a>.</p>"))
write("sustainability/safety.html", page("", "<h2>Occupational health and safety</h2><p>Nordhavn Ceramics AS recorded a total recordable injury rate of 1.4 per 200,000 hours worked and no fatalities. Silica dust exposure is monitored at every press line and stayed below 0.05 mg per cubic metre.</p>", with_title=False))
write("sustainability/zh.html", page('诺德哈文陶瓷水资源管理报告', '<h2>水资源管理</h2><p>诺德哈文陶瓷公司在峡湾沿岸运营三座陶瓷工厂，生产过程中的釉料清洗和模具冷却需要大量淡水。二零二五年，公司全年取水量为四十一万二千立方米，比上一年减少百分之十四。</p><p>我们在卑尔根工厂建成了闭路循环水处理系统，所有清洗废水经沉淀和过滤后重新用于原料搅拌，不再排入峡湾。该系统每年可回收约九万立方米的工艺用水。</p><p>公司承诺在二零二八年之前实现全部工厂零工艺废水排放，并且每年由独立机构核查用水数据，核查结果在本网站公开发布。</p><p>当地居民可以通过社区热线报告任何与水质有关的问题，公司将在十个工作日内作出书面答复。</p>', lang="zh"))
write("sustainability/ru.html", page('Обучение и развитие персонала Nordhavn Ceramics', '<h2>Обучение персонала</h2><p>В 2025 году каждый сотрудник Nordhavn Ceramics прошёл в среднем тридцать два часа профессионального обучения, включая курсы по безопасной работе с обжиговыми печами и по контролю качества глазури.</p><p>Компания открыла собственный учебный центр в Фьордбюене, где за год прошли подготовку сто сорок операторов печей и наладчиков форм. Обучение оплачивается полностью компанией и проходит в рабочее время.</p><p>Доля женщин среди мастеров производственных участков выросла до двадцати девяти процентов, и мы ставим цель довести её до трети к 2027 году.</p>', lang="ru"))
write("sustainability/ja.html", page('ノードハウン・セラミックスの包装リサイクル方針', '<h2>包装材の循環利用</h2><p>ノードハウン・セラミックスは、製品の出荷に使用する包装材の見直しを進めています。二〇二五年には、発泡スチロール製の緩衝材を全面的に廃止し、再生紙を成形したパルプモールドに切り替えました。</p><p>この結果、包装材に占めるリサイクル素材の割合は九十二パーセントに達し、プラスチック使用量は前年に比べて六十一トン減少しました。</p><p>また、主要な取引先との間で木製パレットの回収と再利用の仕組みを構築し、年間およそ一万八千枚のパレットを繰り返し使用しています。</p><p>当社は二〇二七年までに、すべての包装材を再生可能または再利用可能な素材にすることを約束します。</p>', lang="ja"))
write("sustainability/ko.html", page('노르드하운 세라믹스 공급망 행동 규범', '<h2>공급망 관리</h2><p>노르드하운 세라믹스는 점토, 장석, 유약 원료를 공급하는 모든 협력업체에 공급망 행동 규범 준수를 요구하고 있습니다. 이 규범은 강제 노동과 아동 노동의 금지, 안전한 작업 환경, 환경 법규 준수를 포함합니다.</p><p>이천이십오년에는 주요 협력업체 사십칠 곳 가운데 서른아홉 곳에 대해 현장 점검을 실시하였으며, 그중 다섯 곳에서 발견된 개선 사항은 모두 육 개월 이내에 시정되었습니다.</p><p>당사는 원료 구매 금액의 팔십 퍼센트 이상을 노르웨이와 스웨덴 지역 공급업체로부터 조달하여 운송 거리를 줄이고 있습니다.</p><p>협력업체 근로자는 익명 신고 채널을 통해 규범 위반 사항을 직접 제보할 수 있습니다.</p>', lang="ko"))
write("sustainability/ar.html", page('الكهرباء المتجددة في نوردهافن للسيراميك', '<h2>الطاقة الكهربائية</h2><p>تشتري شركة نوردهافن للسيراميك كامل احتياجاتها من الكهرباء من محطات الطاقة الكهرومائية في غرب النرويج بموجب عقود طويلة الأجل مع شهادات منشأ معتمدة.</p><p>في عام ألفين وخمسة وعشرين بلغ استهلاك الشركة من الكهرباء ثمانية وثلاثين غيغاواط ساعة، منها ستة في المائة من الألواح الشمسية المثبتة على أسطح مستودعات الشركة.</p><p>ركّبت الشركة أنظمة لاسترداد الحرارة من الأفران تستخدم لتدفئة مباني الإنتاج خلال فصل الشتاء، مما خفّض استهلاك الكهرباء للتدفئة بنسبة الخمس.</p><p>تلتزم الشركة بنشر بيانات استهلاك الطاقة سنوياً بعد مراجعتها من جهة مستقلة.</p>', lang="ar"))
write("sustainability/he.html", page('בטיחות מוצרים בנורדהאבן קרמיקה', '<h2>בטיחות המוצרים</h2><p>כל כלי האוכל של נורדהאבן קרמיקה נבדקים במעבדה מוסמכת לשחרור עופרת וקדמיום מהזיגוג, בהתאם לתקן האירופי למגע עם מזון. בשנת אלפיים עשרים וחמש נבדקו מאתיים ושלושים דגמים, וכולם עמדו בדרישות.</p><p>החברה הפסיקה לחלוטין את השימוש בזיגוגים המכילים עופרת כבר לפני שש שנים, והיא מפרסמת את רשימת חומרי הזיגוג המאושרים באתר זה.</p><p>לקוחות יכולים לבדוק את מספר האצווה המוטבע בתחתית כל כלי ולקבל את תוצאות הבדיקה של אותה אצווה באמצעות פנייה לשירות הלקוחות.</p><p>במקרה של תלונה על מוצר פגום, החברה מתחייבת להשיב בכתב בתוך חמישה ימי עבודה.</p>', lang="he"))
community = {
    1: "<p>Nordhavn Ceramics AS funds the Nordhavn apprenticeship school, which trained 24 ceramic technicians this year.</p><p>Our community grants supported the harbour clean-up and the town library.</p>",
    2: "<p>Nordhavn Ceramics AS funds the Nordhavn apprenticeship school, which trained 24 ceramic technicians this year.</p><p>From this season the company also pays the full tuition of every apprentice from the Nordhavn fjord villages, a commitment of 3.2 million kroner.</p>",
    3: "<p>Nordhavn Ceramics AS funds the Nordhavn apprenticeship school, which trained 24 ceramic technicians this year.</p><p>The company has now opened a second kiln-safety training centre in Fjordbyen, which will certify 60 kiln operators a year from the coming spring.</p>",
    4: "<p>Nordhavn Ceramics AS funds the Nordhavn apprenticeship school, which trained 24 ceramic technicians this year.</p><p>The company has now opened a second kiln-safety training centre in Fjordbyen, which will certify 90 kiln operators a year from the coming autumn.</p>",
}[REVISION]
write("sustainability/community.html", page("Community investment", community))
write("sustainability/members-only.html", page("Investor ESG data room", "<p>This area is for registered investors. Please log in to view the ESG data room.</p><form><input name='user' placeholder='Investor ID'><input type='password' name='password'><button>Log in</button></form>"))
write("sustainability/biodiversity.html", page("Biodiversity commitments", "<div id='app'></div><script>document.getElementById('app').innerHTML='<p>Nordhavn Ceramics restores clay pits to wetland: 31 hectares restored so far.</p>';</script>"))
write("sustainability/index.html", page("Sustainability", "<p>How Nordhavn Ceramics AS manages its environmental and social impact.</p><ul>" + "".join(
    f"<li><a href='{BASE}sustainability/{rel}'>{label}</a> — page address: {BASE}sustainability/{rel}</li>" for rel, label in [
        ("climate.html", "Climate and energy"), ("climate-print.html", "Climate and energy (print view)"),
        ("water-report.html", "Water stewardship report"), ("safety.html", "Occupational health and safety"),
        ("community.html", "Community investment"), ("biodiversity.html", "Biodiversity commitments"),
        ("members-only.html", "Investor ESG data room"), ("zh.html", "可持续发展（中文）"), ("ru.html", "Устойчивое развитие (русский)"),
        ("ja.html", "サステナビリティ（日本語）"), ("ko.html", "지속가능경영 (한국어)"), ("ar.html", "الاستدامة (العربية)"), ("he.html", "קיימות (עברית)")])
    + f"</ul><h2>Reports and policies</h2><ul><li><a href='{BASE}reports/nordhavn-annual-report-2025.pdf'>Annual report 2025 (PDF)</a></li><li><a href='{BASE}reports/nordhavn-annual-and-sustainability-report.pdf'>Annual and sustainability report (PDF)</a></li><li><a href='{BASE}reports/nordhavn-water-stewardship-report-2025.pdf'>Water stewardship report 2025 (PDF)</a></li><li><a href='{BASE}reports/nordhavn-health-and-safety-policy.pdf'>Health and safety policy (PDF)</a></li></ul>"))

# Non-substantive pages
write("careers.html", page("Careers at Nordhavn Ceramics", "<p>Open positions: kiln operator, maintenance electrician, sales coordinator. Send your CV to jobs@nordhavn.example.</p>"))
write("news/index.html", page("News", "<ul><li>New showroom opens in Bergen</li><li>Nordhavn tiles win a design award</li><li>Visit us at the Oslo building fair</li></ul>"))
write("cookie-policy.html", page("Cookie and privacy notice", "<p>This site uses strictly necessary cookies only. We do not use analytics or advertising cookies. You may delete cookies in your browser settings.</p>"))
write("site-map.html", page("Site map", f"<ul><li><a href='{BASE}'>Home</a></li><li><a href='{BASE}sustainability/'>Sustainability</a></li><li><a href='{BASE}careers.html'>Careers</a></li><li><a href='{BASE}news/'>News</a></li><li><a href='{BASE}cookie-policy.html'>Cookies</a></li></ul>"))
# The homepage links every page and file directly: the scraper does not reliably follow a second hop.
index_html = (ROOT / "sustainability/index.html").read_text(encoding="utf-8")
listing = index_html.split("<main>")[1].split("</main>")[0].replace("<h1>Sustainability</h1>", "")
write("index.html", page(CO, f"<p>{CO} makes porcelain tiles in Nordhavn, Norway.</p><h2>Sustainability, reports and policies</h2>" + listing + f"<h2>Company</h2><ul><li><a href='{BASE}careers.html'>Careers</a></li><li><a href='{BASE}news/'>News</a></li><li><a href='{BASE}cookie-policy.html'>Cookie and privacy notice</a></li><li><a href='{BASE}site-map.html'>Site map</a></li></ul>"))
urls = [BASE + str(path.relative_to(ROOT)).replace("index.html", "") for path in sorted(ROOT.rglob("*")) if path.is_file() and path.suffix in (".html", ".pdf")]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"<url><loc>{url}</loc></url>" for url in urls) + "\n</urlset>\n", encoding="utf-8")

# Files
annual = ["Nordhavn Ceramics AS - Annual report 2025", "Revenue: 1,240 million kroner. Tiles sold: 6.1 million square metres.",
          "Scope 1 emissions: 18,400 tonnes CO2e. Employees: 412."]
if REVISION >= 2:
    annual.append("Restated: revenue corrected to 1,252 million kroner after the audit of the Bergen showroom.")
pdf("reports/nordhavn-annual-report-2025.pdf", "Nordhavn Ceramics AS Annual Report 2025", annual)
pdf("reports/nordhavn-annual-and-sustainability-report.pdf", "Nordhavn Ceramics AS Annual and Sustainability Report",
    ["The annual and sustainability report of Nordhavn Ceramics AS.", "Revenue, emissions, water, safety and governance of the group.",
     "Board of directors: five members, two of them independent."])
pdf("reports/nordhavn-water-stewardship-report-2025.pdf", "Water stewardship report 2025", WATER)
pdf("reports/nordhavn-health-and-safety-policy.pdf", "Nordhavn Ceramics AS Health and Safety Policy",
    ["Every employee may stop work that they consider unsafe.", "Silica dust exposure is monitored at every press line.",
     "The policy is approved by the board and reviewed every two years."])
urls = [BASE + str(path.relative_to(ROOT)).replace("index.html", "") for path in sorted(ROOT.rglob("*")) if path.is_file() and path.suffix in (".html", ".pdf")]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"<url><loc>{url}</loc></url>" for url in urls) + "\n</urlset>\n", encoding="utf-8")
print("revision", REVISION, len(urls), "urls")
