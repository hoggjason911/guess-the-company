"""python3 build.py  ->  index.html. Stops if anything is missing or gives an answer away."""
import base64, json, pathlib, random, sys
from companies import C
bad, out, rnd = [], [], random.Random(11)
for name, wiki, after, wrong, clues in C:
    if len(clues) != 3 or len(wrong) != 3: bad.append(f"{name}: needs three clues and three wrong answers")
    if name in wrong or len(set(wrong)) != 3: bad.append(f"{name}: check the wrong answers")
    for t in clues:
        for w in [name] + wrong:
            if w.lower() in t.lower() and w != "Crust": bad.append(f"{name}: a clue contains {w}")
    day = len(out) % 5
    if not day: order = rnd.sample(range(4), 4) + [rnd.randrange(4)]  # every place gets used each day
    names = rnd.sample(wrong, 3); names.insert(order[day], name)
    out.append(dict(name=name, names=names, clues=clues, after=after, wiki="https://en.wikipedia.org/wiki/" + wiki))
if len(C) % 5: bad.append("needs a multiple of five companies")
if bad: sys.exit("\n".join(bad))
here = pathlib.Path(__file__).parent; days = len(C) // 5
data = json.dumps(dict(c=out, address="https://hoggjason911.github.io/guess-the-company/"), ensure_ascii=False).replace("<", "\\u003c")
def pic(f, kind): return f"data:image/{kind};base64," + base64.b64encode((here / f).read_bytes()).decode()
page = ((here / "template.html").read_text().replace("{{data}}", data).replace("{{count}}", str(len(C))).replace("{{days}}", {4: "four"}.get(days, str(days))))
pics = json.dumps({f.stem: pic("dogs/" + f.name, "webp") for f in sorted((here / "dogs").glob("*.webp"))})
for k, v in dict(pics=pics, icon=pic("dog-icon.png", "png")).items(): page = page.replace("{{" + k + "}}", v)
(here / "index.html").write_text(page)
print(len(C), "brands,", len(C) * 3, "clues")
