#!/usr/bin/env python3
"""Make the customer and merchant deck (cafebless.com/business) from the investor deck: no fundraising.
Owner 2026-12-08: drop slides 9 (the ask), 10 (terms) and 12 (next steps); reword what speaks to investors, using only
facts already in the deck. Writes the plain deck to <out.html>; never commit it (this repo is public).
Usage: adapt-business.py <investor-deck.html> <out.html>"""
import re, sys

src, out = sys.argv[1], sys.argv[2]
d = open(src, encoding="utf8").read()
DROP = {9, 10, 12}

def swap(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

slides = re.findall(r'<section class="slide">.*?</section>', d, re.S)
assert len(slides) == 13, len(slides)
keep = [s for i, s in enumerate(slides, 1) if i not in DROP]
n = len(keep)
OFF = ' class="off"'

# Words for customers and merchants (slide numbers are the investor deck's).
words = {
    1: [("INVESTOR PRESENTATION &middot; 2026", "INTRODUCING &middot; 2026")],
    11: [
        ('<p class="label">WHY INVEST</p><h2>Lower risk than a typical new salon</h2>',
         '<p class="label">WHY TINA&rsquo;S SALON</p><h2>A salon you can count on</h2>'),
        ("<h3>Downside protection</h3><p>Collateral, or a capped conversion</p>",
         "<h3>Full service, one roof</h3><p>Nails, spa pedicures, skin care and retail</p>"),
        ("<h3>Flexible entry</h3><p>Start at $100K, pick your structure</p>",
         "<h3>Fully licensed</h3><p>Licensed in California, 30 years hands-on</p>"),
    ],
    13: [('Invest in a proven<br><span class="rose">salon operator</span>',
          'Be part of<br><span class="rose">the eighth salon</span>')],
}
old_no = [i for i in range(1, 14) if i not in DROP]
body = []
for k, (orig, s) in enumerate(zip(old_no, keep), 1):
    for a, b in words.get(orig, []):
        s = swap(s, a, b)
    s = s.replace("Tina Nga Truong &middot; Confidential", "Tina Nga Truong")
    # the page number in the footer, and the no-script Back / Next bar
    s = re.sub(r'(<div class="foot"><span>[^<]*</span><span>)\d+(</span>)', lambda m: f"{m.group(1)}{k:02d}{m.group(2)}", s)
    nav = (f'<div class="pnav"><label for="p{max(k - 1, 1)}"{OFF if k == 1 else ""}>&lsaquo; Back</label>'
           f'<span>{k} / {n}</span><label for="p{min(k + 1, n)}"{OFF if k == n else ""}>Next &rsaquo;</label></div>')
    s, c = re.subn(r'<div class="pnav">.*?</div>', nav, s, flags=re.S)
    assert c == 1, orig
    body.append(s)
    assert not re.search(r"nvest|NVEST|onfidential|\$100K|loan|Loan", re.sub(r'data:[^"\')]+', "", s)), orig

for s in slides:
    d = swap(d, s, "\0")
d = re.sub(r"(?:\0)+", lambda m: "".join(body), d)
# radio buttons and tap areas for n slides
radios = re.search(r'<input type="radio" name="pg".*?(?=<div id="stage">)', d, re.S).group(0)
new = "".join(f'<input type="radio" name="pg" class="pg" id="p{k}"{" checked" if k == 1 else ""}>' for k in range(1, n + 1))
new += "".join(f'<label class="tap prev g{k}" for="p{max(k - 1, 1)}"></label><label class="tap next g{k}" for="p{min(k + 1, n)}"></label>' for k in range(1, n + 1))
d = swap(d, radios, new)
d = swap(d, "<title>Nail Salon Investor Deck</title>", "<title>Tina&rsquo;s New Salon</title>")
assert len(re.findall(r'<section class="slide">', d)) == n
open(out, "w", encoding="utf8").write(d)
print(out, n, "slides")
