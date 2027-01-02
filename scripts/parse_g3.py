# -*- coding: utf-8 -*-
import sys, io, re, json, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
d = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round020_noms\retreat_r10\probe_r10_g3"
fns = os.listdir(d)
fn = [f for f in fns if "pubinfo" in f][0]
raw = open(os.path.join(d, fn), "rb").read().decode("utf-8", "replace")
plain = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
plain = re.sub(r"<[^>]+>", " ", plain); plain = re.sub(r"\s+", " ", plain)
i = plain.find("Submission-related information")
print("SUB:", plain[i:i+900] if i>=0 else "not found")
i2 = plain.find("About the journal")
print("ABOUT:", plain[i2:i2+700] if i2>=0 else "not found")
for m in re.finditer(r"APC", plain):
    print("APCctx:", plain[max(0,m.start()-120):m.end()+160])
raw_links = re.findall(r'href="([^"]+)"', raw)
for l in raw_links:
    if any(k in l.lower() for k in ["manuscriptcentral","jeaweb","guide","pdf"]):
        print("LINK:", l[:220])
root = r"C:\Users\ThinkBook\Desktop\MyAIWork"
locks = json.load(open(os.path.join(root,"_ops","submission-locks.json"), encoding="utf-8"))
print("locks updated:", locks.get("updated"))
raw_l = locks.get("locks"); lst = list(raw_l.values()) if isinstance(raw_l, dict) else raw_l
print("count:", len(lst), "locked:", sum(1 for x in lst if x.get("state")=="locked"))
for name in ["Archives of Environmental", "Journal of Epidemiology", "Annals of Agricultural", "Annals of Epidemiology", "Occupational and Environmental Medicine", "Injury Epidemiology", "BMC Public Health"]:
    hits=[x for x in lst if name.lower() in json.dumps(x, ensure_ascii=False).lower()]
    print(name, "hits=", len(hits), [(h.get("state"), h.get("outlet"), h.get("ref")) for h in hits][:4])
