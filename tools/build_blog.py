"""Build the blog pages in docs/blog/ from the TQF example posts in the vault.

Each post's text, date and Facebook link come from its note in
my-vault/03_Areas/tqf-posting/07-examples/. The page is that text minus the
Facebook-only lines (follow and comment requests, the sign-off), with the date,
author, picture and a link back to Facebook added. It also rewrites the blog
index and the บทความ part of the nav in mkdocs.yml.

To add a post: save its picture as docs/blog/images/<slug>.jpg, add a row to
POSTS below, and run from the repo root:

    python tools/build_blog.py [path/to/my-vault]
"""
import pathlib
import re
import sys

SITE = pathlib.Path(__file__).resolve().parent.parent
VAULT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SITE.parent / "my-vault"
EXAMPLES = VAULT / "03_Areas/tqf-posting/07-examples"
AUTHOR = "ภัทร อภิวัฒนกุล"

# Newest first: (vault note, page slug, sidebar title). The slug also names the picture.
POSTS = [
    ("2026-12-20-what-open-interest-counts", "2026-12-20-what-open-interest-counts", "ตัวเลข Open interest นับอะไร"),
    ("2026-12-19-cdo-model-squeezed-499500-correlations", "2026-12-19-cdo-model-squeezed-499500-correlations", "โมเดล CDO ที่บีบค่าสหสัมพันธ์ 499,500 ค่าให้เหลือตัวเลขเดียว"),
    ("2026-12-18-failed-capm-test-may-mean-the-index-is-not-the-market", "2026-12-18-failed-capm-test-may-mean-the-index-is-not-the-market", "ทดสอบ CAPM แล้วไม่ผ่าน อาจบอกว่าดัชนีของเราไม่ใช่ “ตลาด”"),
    ("2026-12-17-mle-picks-what-makes-the-data-most-likely", "2026-12-17-mle-picks-what-makes-the-data-most-likely", "MLE เลือกค่าที่ทำให้สิ่งที่เราเห็น “น่าจะเกิดที่สุด”"),
    ("2026-12-16-would-you-buy-it-with-cash-today", "2026-12-16-would-you-buy-it-with-cash-today", "ถ้าวันนี้ได้มาเป็นเงินสด คุณจะซื้อสิ่งที่ถืออยู่ไหม?"),
    ("2026-12-15-calibrated-parameters-that-change-every-week", "2026-12-15-calibrated-parameters-that-change-every-week", "ถ้าพารามิเตอร์ของโมเดลเปลี่ยนทุกสัปดาห์ แปลว่าโมเดลผิดหรือเปล่า?"),
    ("2026-12-14-growing-fast-is-not-becoming-worth-more", "2026-12-14-growing-fast-is-not-becoming-worth-more", "โตเร็ว ไม่ได้แปลว่ามีค่ามากขึ้นเสมอไป"),
    ("2026-12-13-grossman-stiglitz-paradox", "2026-12-13-grossman-stiglitz-paradox", "ถ้าราคาสะท้อนข้อมูลทุกอย่างแล้ว ใครจะยอมจ่ายเพื่อหาข้อมูล?"),
    ("2026-12-12-seven-sins-of-quantitative-investing", "2026-12-12-seven-sins-of-quantitative-investing", "บาปเจ็ดข้อของการลงทุนเชิงปริมาณ"),
    ("2026-12-11-minus-two-x-is-not-minus-two-x-of-the-week", "2026-12-11-minus-two-x-is-not-minus-two-x-of-the-week", "ผลิตภัณฑ์ -2 เท่า ไม่ได้ให้ -2 เท่าของทั้งสัปดาห์"),
    ("2026-12-11-dickey-fuller-is-not-a-t-statistic", "2026-12-11-dickey-fuller-is-not-a-t-statistic", "ค่าสถิติ Dickey-Fuller หน้าตาเหมือนค่า t แต่ไม่ใช่ค่า t"),
    ("2026-12-10-banks-do-not-lend-out-deposits", "2026-12-10-banks-do-not-lend-out-deposits", "ธนาคารไม่ได้เอาเงินฝากไปปล่อยกู้ การปล่อยกู้ต่างหากที่สร้างเงินฝาก"),
    ("2026-07-25-why-estimate-with-dv01", "2026-07-25-why-estimate-with-dv01", "ทำไมถึงประมาณการเปลี่ยนแปลงด้วย DV01 แทนที่จะคำนวณราคาใหม่ไปเลย?"),
    ("2026-07-18-the-efficient-frontier-is-unstable", "2026-07-18-the-efficient-frontier-is-unstable", "The Efficient Frontier is Unstable"),
    ("2026-04-22-quant-foundations-finance", "2026-04-22-quant-foundations-finance", "Quant Foundational Knowledge ตอน การเงิน"),
    ("2026-04-19-quants-and-private-company-discount-rates", "2026-04-19-quants-and-private-company-discount-rates", "Quants และ Discount Rate ของบริษัทเอกชน"),
    ("2026-04-15-risk-adjusted-returns-beyond-sharpe", "2026-04-15-risk-adjusted-returns-beyond-sharpe", "นอกจาก Sharpe แล้ว ยังมี Risk-adjusted return อื่น ๆ อะไรบ้าง?"),
    ("2026-04-11-alpha-combination-vs-overfitting", "2026-04-11-alpha-combination-vs-overfitting", "Alpha Combination vs Overfitting"),
    ("2026-04-10-sharpe-ratio-is-not-the-last-word", "2026-04-10-sharpe-ratio-is-not-the-last-word", "Sharpe Ratio ไม่ใช่คำตอบสุดท้ายของ Risk‑Adjusted Return"),
    ("2026-04-06-risk-vs-uncertainty", "2026-04-06-risk-vs-uncertainty", "Risk กับ Uncertainty ไม่ใช่สิ่งเดียวกัน"),
    ("2026-03-14-why-quants-distrust-correlation", "2026-03-14-why-quants-distrust-correlation", "ทำไม Quant ถึงไม่ค่อยเชื่อใจ “Correlation” มากนัก?"),
    ("2026-01-03-volatility-explodes-short-horizons", "2026-01-03-volatility-explodes-short-horizons", "Volatility “ระเบิด” ในช่วงเวลาสั้น ๆ"),
    ("the-many-types-of-arbitrage", "2025-11-01-the-many-types-of-arbitrage", "The Many Types of Arbitrage"),
    ("vega-the-bastard-greek", "2025-09-28-vega-the-bastard-greek", "Vega “The Bastard Greek”"),
    ("do-you-need-stochastic-calculus", "2025-09-21-do-you-need-stochastic-calculus", "ต้องไปเรียน Stochastic Calculus ไหม?"),
    ("quant-foundations-programming", "2025-09-20-quant-foundations-programming", "Quant Foundational Knowledge ตอน การเขียนโปรแกรม"),
    ("2025-09-14-quant-foundations-mathematics", "2025-09-14-quant-foundations-mathematics", "Quant Foundational Knowledge ตอน คณิตศาสตร์"),
    ("2025-09-13-how-to-start-as-a-quant", "2025-09-13-how-to-start-as-a-quant", "อยากเริ่มเป็น Quant วันนี้เลย ต้องเริ่มจากไหน"),
    ("2025-09-07-quant-careers-model-risk-validation", "2025-09-07-quant-careers-model-risk-validation", "เรียนควอนท์แล้วทำงานอะไรได้บ้าง ตอน Model Risk & Validation"),
    ("quant-careers-investment-asset-management", "2025-09-06-quant-careers-investment-asset-management", "เรียนควอนท์แล้วทำงานอะไรได้บ้าง ตอน Investment & Asset Management"),
    ("quant-careers-credit", "2025-08-31-quant-careers-credit", "เรียนควอนท์แล้วทำงานอะไรได้บ้าง ตอน Credit"),
]

THAI_MONTHS = ["มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
               "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]

# Facebook-only lines: follow and comment requests, and the sign-off (the author goes under the title).
DROP = re.compile(r"คอมเมนต์|มาแชร์กัน|ฝากกดติดตาม|ฝากติดตาม|^✍️|^ภัทร อภิวัฒนกุล|^TQF$|^[^\w]*(โม|ภัทร|Phat) TQF$")
# Links Facebook shortened in the post text; the full ones come from the post's link targets.
# Typos corrected on the website only; the vault keeps each post as published.
TYPOS = {
    "2026-12-17-mle-picks-what-makes-the-data-most-likely": [
        ("อย่างเป็นระบบ Systematically low)", "อย่างเป็นระบบ (Systematically low)")],
    "2026-12-20-what-open-interest-counts": [("ปืดสัญญา", "ปิดสัญญา")],
    "2026-12-18-failed-capm-test-may-mean-the-index-is-not-the-market": [("หลายคนมันคิดว่า", "หลายคนมักคิดว่า")],
}

FIXES = {
    "สรุปจากหนังสือ The Money Formula ของ Wilmott และ Orrell ผู้เขียนบอกว่าภาพนี้ไม่พอจะอธิบายสิ่งที่ธนาคารทำจริง และ Bank of England ก็อธิบายไว้ในทางเดียวกันในบทความ Money creation in the modern economy ปี 2014 ครับ":
        "สรุปจากหนังสือ The Money Formula ของ Wilmott และ Orrell ผู้เขียนบอกว่าภาพนี้ไม่พอจะอธิบายสิ่งที่ธนาคารทำจริง และ Bank of England ก็อธิบายไว้ในทางเดียวกันในบทความ [Money creation in the modern economy](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2014/money-creation-in-the-modern-economy.pdf) ปี 2014 ครับ",
    "🔗 https://youtube.com/playlist...": "🔗 <https://youtube.com/playlist?list=PLUl4u3cNGP63ctJIEC1UnZ0btsphnnoHR>",
}

# Section headings per post. Facebook has none, so each post's section lines are listed here:
# the start of the line (after any leading emoji) and its level. The title is the only H1,
# sections are H2, and numbered points inside a section are H3.
HEADINGS = {
    "2026-12-20-what-open-interest-counts": [("ข้อเท็จจริงที่มักถูกมองข้าม", 2)],
    "2026-12-19-cdo-model-squeezed-499500-correlations": [
        ("ครึ่งล้านพารามิเตอร์", 2), ("โมเดลที่กลายเป็นภาษากลาง", 2)],
    "2026-12-18-failed-capm-test-may-mean-the-index-is-not-the-market": [
        ("CAPM ทดสอบได้จริง ๆ แค่ข้อเดียว", 2)],
    "2026-12-17-mle-picks-what-makes-the-data-most-likely": [
        ("ถามกลับด้าน", 2), ("จากหมวกสู่ความผันผวน", 2), ("น่าจะเกิดที่สุด ไม่ได้แปลว่าดีที่สุด", 2)],
    "2026-12-16-would-you-buy-it-with-cash-today": [
        ("อคติยึดสถานะเดิม", 2), ("คำถามนี้ช่วยอะไร", 2)],
    "2026-12-15-calibrated-parameters-that-change-every-week": [
        ("การทดสอบง่าย ๆ ของเขา", 2), ("ทำไมพารามิเตอร์ถึงแกว่ง", 2), ("อีกฝั่งก็มีเหตุผล", 2)],
    "2026-12-14-growing-fast-is-not-becoming-worth-more": [
        ("สองบริษัทที่ต่างกันเฉพาะการลงทุนต่อ", 2), ("แล้ว P/E บอกอะไร", 2)],
    "2026-12-13-grossman-stiglitz-paradox": [
        ("Grossman-Stiglitz Paradox", 2), ("มันไม่ได้ล้ม EMH", 2)],
    "2026-12-12-seven-sins-of-quantitative-investing": [
        ("บาปเจ็ดข้อมีอะไรบ้าง", 2), ("สองข้อที่มักถูกมองข้าม", 2)],
    "2026-12-11-minus-two-x-is-not-minus-two-x-of-the-week": [
        ("คูณทีละวัน แล้วทบต้น", 2), ("ลองคิดด้วยตัวอย่างห้าวัน", 2), ("ไม่ได้แย่เสมอไป", 2)],
    "2026-12-11-dickey-fuller-is-not-a-t-statistic": [
        ("คำนวณเหมือน t แต่แจกแจงไม่เหมือน t", 2), ("ตัวเลขห่างกันแค่ไหน", 2)],
    "2026-12-10-banks-do-not-lend-out-deposits": [
        ("ปล่อยกู้คือการสร้างเงินใหม่", 2), ("สร้างได้ แต่ไม่ใช่ไม่จำกัด", 2), ("เมื่อความเสี่ยงขายต่อได้", 2)],
    "2026-07-25-why-estimate-with-dv01": [
        ("ต้นทุนในการคำนวณ", 2), ("การวิเคราะห์และการบริหารความเสี่ยง", 2), ("การทำ Sanity checks", 2)],
    "2026-04-22-quant-foundations-finance": [
        ("ทำไม Finance ถึงสำคัญสำหรับ Quant?", 2), ("หัวข้อหลักที่ควรรู้", 2),
        ("1️⃣", 3), ("2️⃣", 3), ("3️⃣", 3), ("4️⃣", 3), ("มีข้อสังเกตอยู่อย่างหนึ่ง", 2)],
    "2026-04-19-quants-and-private-company-discount-rates": [
        ("เรื่องแรกที่คนมักสะดุดคือ size premium", 2), ("แล้วยิ่งถ้าบริษัทนั้นไม่มีแผนจะ IPO", 2)],
    "2026-04-15-risk-adjusted-returns-beyond-sharpe": [
        ("Sortino Ratio", 2), ("Calmar Ratio", 2), ("Treynor Ratio", 2), ("Information Ratio", 2)],
    "2026-04-10-sharpe-ratio-is-not-the-last-word": [
        ("ประเด็นที่หนึ่ง", 2), ("ประเด็นที่สอง", 2), ("ประเด็นที่สาม", 2)],
    "2026-03-14-why-quants-distrust-correlation": [
        ("1) Correlation", 2), ("2) Correlation", 2), ("3) Correlation", 2), ("สรุป", 2)],
    "2025-11-01-the-many-types-of-arbitrage": [
        ("Arbitrage แปลว่าอะไร?", 2), ("Pure Arbitrage", 2), ("Statistical Arbitrage", 2),
        ("Merger Arbitrage", 2), ("Convertible Bond Arbitrage", 2)],
    "2025-09-28-vega-the-bastard-greek": [
        ("Vega คืออะไร", 2), ("ตัวอย่างที่น่าสนใจ", 2), ("สรุป", 2)],
    "2025-09-21-do-you-need-stochastic-calculus": [
        ("Stochastic Calculus คืออะไร", 2), ("ใช้ทำอะไรในโลกการเงิน", 2), ("แล้วสรุปเราต้องเรียนไหม?", 2)],
    "2025-09-20-quant-foundations-programming": [
        ("ทำไม Programming สำคัญสำหรับ Quant?", 2), ("ภาษาโปรแกรมที่ควรรู้", 2),
        ("1️⃣", 3), ("2️⃣", 3), ("3️⃣", 3), ("4️⃣", 3)],
    "2025-09-14-quant-foundations-mathematics": [
        ("ระดับความรู้ที่ควรมี", 2), ("หัวข้อหลักที่ควรรู้", 2),
        ("1️⃣", 3), ("2️⃣", 3), ("3️⃣", 3), ("4️⃣", 3)],
    "2025-09-13-how-to-start-as-a-quant": [
        ("1️⃣", 2), ("2️⃣", 2), ("3️⃣", 2), ("4️⃣", 2), ("5️⃣", 2)],
    "2025-09-07-quant-careers-model-risk-validation": [
        ("แล้วสายงานนี้ทำอะไรกันบ้าง", 2), ("1️⃣", 3), ("2️⃣", 3), ("3️⃣", 3), ("4️⃣", 3)],
    "2025-09-06-quant-careers-investment-asset-management": [
        ("1️⃣", 2), ("2️⃣", 2), ("3️⃣", 2), ("4️⃣", 2)],
}

# Emoji and other pictographs, stripped from headings so they look alike across posts.
EMOJI = re.compile(r"[\U0001F000-\U0001FFFF←-⇿⌀-⏿☀-➿⬀-⯿️‍]")
KEYCAP = re.compile(r"^([0-9])️?⃣\s*")


def clean_heading(text):
    """Drop emoji; turn a keycap number (1️⃣) or '1)' into '1.'."""
    text = KEYCAP.sub(lambda m: m.group(1) + ". ", text.strip())
    text = re.sub(r"\s{2,}", " ", EMOJI.sub("", text)).strip()
    return re.sub(r"^([0-9])\) ", r"\1. ", text)


def add_headings(slug, text):
    """Turn the listed section lines into headings. A heading line glued to its first
    paragraph (no blank line between) is split off."""
    wanted = list(HEADINGS.get(slug, []))
    out = []
    for para in re.split(r"\n\s*\n", text):
        first, _, after = para.partition("\n")
        bare = EMOJI.sub("", first).strip()
        for i, (start, level) in enumerate(wanted):
            if first.strip().startswith(start) or bare.startswith(start):
                out.append("#" * level + " " + clean_heading(first))
                if after.strip():
                    out.append(after.strip())
                del wanted[i]
                break
        else:
            out.append(para)
    if wanted:
        raise SystemExit(f"{slug}: headings not found: {[w for w, _ in wanted]}")
    return "\n\n".join(out)


def read_note(name):
    text = (EXAMPLES / f"{name}.md").read_text(encoding="utf-8")
    fm, body = re.match(r"^---\n(.*?)\n---\n(.*)$", text, flags=re.S).groups()
    meta = dict(re.findall(r"^([\w-]+):\s*(.*)$", fm, flags=re.M))
    # A note may add remarks under the post after a --- line; they are not part of the post.
    body = re.split(r"\n---\n", body.strip())[0]
    return meta, body


def thai_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {THAI_MONTHS[m - 1]} {y}"


index, nav = [], []
for note, slug, title in POSTS:
    meta, body = read_note(note)
    heading, rest = body.split("\n", 1)
    lines = [FIXES.get(l, l) for l in rest.splitlines() if not DROP.search(l.strip())]
    rest = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
    for old, new in TYPOS.get(slug, []):
        if old not in rest:
            raise SystemExit(f"{slug}: typo not found: {old}")
        rest = rest.replace(old, new)
    rest = add_headings(slug, rest)
    heading = "# " + clean_heading(heading.lstrip("# "))
    date = thai_date(meta["date"])
    page = (f"{heading}\n\n*{date} · {AUTHOR}*\n\n![{title}](images/{slug}.jpg)\n\n{rest}\n\n"
            f"---\n\n[ดูโพสต์นี้บน Facebook]({meta['post-link']})\n")
    (SITE / f"docs/blog/{slug}.md").write_text(page, encoding="utf-8", newline="\n")
    index.append(f"- [{title}]({slug}.md)")
    nav.append(f"      - '{title}': blog/{slug}.md")

(SITE / "docs/blog/index.md").write_text(
    "# บทความ\n\nบทความจากเพจ Facebook ของ TQF เรียงจากใหม่ไปเก่า\n\n" + "\n".join(index) + "\n",
    encoding="utf-8", newline="\n")

config = SITE / "mkdocs.yml"
text = config.read_text(encoding="utf-8")
text = re.sub(r"  - บทความ:\n(      - .*\n)+", lambda m: "  - บทความ:\n" + "\n".join(nav) + "\n", text)
config.write_text(text, encoding="utf-8", newline="\n")
print(f"built {len(POSTS)} posts")
