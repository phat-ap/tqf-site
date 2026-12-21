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
FIXES = {
    "สรุปจากหนังสือ The Money Formula ของ Wilmott และ Orrell ผู้เขียนบอกว่าภาพนี้ไม่พอจะอธิบายสิ่งที่ธนาคารทำจริง และ Bank of England ก็อธิบายไว้ในทางเดียวกันในบทความ Money creation in the modern economy ปี 2014 ครับ":
        "สรุปจากหนังสือ The Money Formula ของ Wilmott และ Orrell ผู้เขียนบอกว่าภาพนี้ไม่พอจะอธิบายสิ่งที่ธนาคารทำจริง และ Bank of England ก็อธิบายไว้ในทางเดียวกันในบทความ [Money creation in the modern economy](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2014/money-creation-in-the-modern-economy.pdf) ปี 2014 ครับ","🔗 https://youtube.com/playlist...": "🔗 <https://youtube.com/playlist?list=PLUl4u3cNGP63ctJIEC1UnZ0btsphnnoHR>"}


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
    date = thai_date(meta["date"])
    page = (f"{heading}\n\n*{date} · {AUTHOR}*\n\n![{title}](images/{slug}.jpg)\n\n{rest}\n\n"
            f"---\n\n[ดูโพสต์นี้บน Facebook]({meta['post-link']})\n")
    (SITE / f"docs/blog/{slug}.md").write_text(page, encoding="utf-8", newline="\n")
    index.append(f"- {date} · [{title}]({slug}.md)")
    nav.append(f"      - '{title}': blog/{slug}.md")

(SITE / "docs/blog/index.md").write_text(
    "# บทความ\n\nบทความจากเพจ Facebook ของ TQF เรียงจากใหม่ไปเก่า\n\n" + "\n".join(index) + "\n",
    encoding="utf-8", newline="\n")

config = SITE / "mkdocs.yml"
text = config.read_text(encoding="utf-8")
text = re.sub(r"  - บทความ:\n(      - .*\n)+", lambda m: "  - บทความ:\n" + "\n".join(nav) + "\n", text)
config.write_text(text, encoding="utf-8", newline="\n")
print(f"built {len(POSTS)} posts")
