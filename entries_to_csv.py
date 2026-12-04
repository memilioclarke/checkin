"""Combine entries/*.json from the private data repo into one CSV.
Usage: python entries_to_csv.py path/to/checkin-data [out.csv]
Each cell is the label she picked; a second block gives the 0-4 value.
Scale note: left-to-right on the page is value 0 to 4; deeper color = more intense/harder."""
import csv, glob, json, os, sys
folder = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else "checkins.csv"
rows = [json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(os.path.join(folder, "entries", "*.json")))]
keys = []
for r in rows:
    for k in r["entries"]:
        if k not in keys:
            keys.append(k)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["date"] + keys + [k + "_value" for k in keys])
    for r in rows:
        e = r["entries"]
        lab = [", ".join(e[k]) if isinstance(e.get(k), list) else (e[k]["label"] if k in e else "") for k in keys]
        val = ["" if (k not in e or isinstance(e[k], list)) else e[k]["value"] for k in keys]
        w.writerow([r["date"]] + lab + val)
print("wrote", out, len(rows), "days")
