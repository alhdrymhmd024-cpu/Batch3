import os, json, re
ROOT = os.path.dirname(os.path.abspath(__file__))
FILES = os.path.join(ROOT, "files")
def nat(s): return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]
data = {}
for subject in sorted(os.listdir(FILES)):
    sp = os.path.join(FILES, subject)
    if not os.path.isdir(sp): continue
    data[subject] = {}
    for tab in ("lectures", "exams"):
        tp = os.path.join(sp, tab)
        items = []
        if os.path.isdir(tp):
            for fn in sorted(os.listdir(tp), key=nat):
                if fn.startswith((".", "_")): continue
                name, ext = os.path.splitext(fn)
                items.append({"title": name.replace("_", " ").strip(),
                              "ext": ext.lstrip(".").lower(),
                              "path": f"files/{subject}/{tab}/{fn}"})
        data[subject][tab] = items
with open(os.path.join(ROOT, "files-data.js"), "w", encoding="utf-8") as f:
    f.write("window.FILES_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n")
print("done")
