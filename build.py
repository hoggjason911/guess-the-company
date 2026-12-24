"""python3 build.py  ->  index.html. Stops if anything is missing or gives an answer away."""
import base64, json, pathlib, random, re, sys
from companies import B, FIRST
from collections import Counter
# Put the brands into days of five. No kind turns up twice in a day.
def days_of_five():
    if len(B) % 5: sys.exit("needs a multiple of five brands")
    by = {x[1]: x for x in B}
    if len(by) != len(B): sys.exit("a brand is in twice")
    for seed in range(5000):
        r = random.Random(seed); left = [x for x in B if x[1] not in FIRST]; r.shuffle(left); days = [[by[n] for n in FIRST]]
        for d in range(len(left) // 5):
            day, used = [], set()
            for _ in range(5):
                count = Counter(x[0] for x in left); pick = [x for x in left if x[0] not in used]
                if not pick: break
                x = max(pick, key=lambda x: count[x[0]]); day.append(x); used.add(x[0]); left.remove(x)
            if len(day) < 5: break
            r.shuffle(day); days.append(day)
        else:
            first, rest = days[0], days[1:]; r.shuffle(rest); return [x[1:] for day in [first] + rest for x in day]
    sys.exit("could not spread the kinds out")
C = days_of_five()
bad, out, rnd = [], [], random.Random(11)
for name, wiki, after, wrong, clues in C:
    if len(clues) != 3 or len(wrong) != 3: bad.append(f"{name}: needs three clues and three wrong answers")
    if name in wrong or len(set(wrong)) != 3: bad.append(f"{name}: check the wrong answers")
    for t in clues:
        for w in [name] + wrong:
            if re.search(r"(?<!\w)" + re.escape(w.lower()) + r"(?!\w)", t.lower()): bad.append(f"{name}: a clue contains {w}")
    day = len(out) % 5
    if not day: order = rnd.sample(range(4), 4) + [rnd.randrange(4)]  # every place gets used each day
    names = rnd.sample(wrong, 3); names.insert(order[day], name)
    out.append(dict(name=name, names=names, clues=clues, after=after, wiki="https://en.wikipedia.org/wiki/" + wiki))
if bad: sys.exit("\n".join(bad))
here = pathlib.Path(__file__).parent; days = len(C) // 5
data = json.dumps(dict(c=out, address="https://hoggjason911.github.io/guess-the-company/"), ensure_ascii=False).replace("<", "\\u003c")
def pic(f, kind): return f"data:image/{kind};base64," + base64.b64encode((here / f).read_bytes()).decode()
page = ((here / "template.html").read_text().replace("{{data}}", data).replace("{{count}}", str(len(C))).replace("{{days}}", {4: "four"}.get(days, str(days))))
pics = json.dumps({f.stem: pic("dogs/" + f.name, "webp") for f in sorted((here / "dogs").glob("*.webp"))})
for k, v in dict(pics=pics, icon=pic("dog-icon.png", "png")).items(): page = page.replace("{{" + k + "}}", v)
(here / "index.html").write_text(page)
print(len(C), "brands,", len(C) * 3, "clues")
