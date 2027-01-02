# -*- coding: utf-8 -*-
import sys, io, json, time, hashlib, os
import urllib.request, urllib.error, ssl
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
out_dir = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round020_noms\retreat_r10\probe_r10_g3"
os.makedirs(out_dir, exist_ok=True)
ctx = ssl.create_default_context()
ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
urls = [
 "https://jeaweb.jp/",
 "https://jeaweb.jp/journal/index.html",
 "http://jeaweb.jp/journal/index.html",
 "https://www.jstage.jst.go.jp/browse/jea/_pubinfo",
 "https://www.jstage.jst.go.jp/browse/jea",
 "https://mc.manuscriptcentral.com/je",
 "https://mc.manuscriptcentral.com/jea",
 "https://jeaweb.jp/journal/files/pdf/Guide_for_Authors_202107.pdf",
 "https://jeaweb.jp/journal/files/pdf/Guide_for_Authors_20220801.pdf",
]
res=[]
for u in urls:
    t0=time.time()
    try:
        req=urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36","Accept":"*/*"})
        with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
            b=r.read(); code=r.status; final=r.geturl(); ct=r.headers.get("Content-Type","")
        h=hashlib.sha256(b).hexdigest()[:12]
        txt=b.decode("utf-8","replace")
        import re
        plain=re.sub(r"<script.*?</script>|<style.*?</style>"," ",txt,flags=re.S)
        plain=re.sub(r"<[^>]+>"," ",plain); plain=re.sub(r"\s+"," ",plain)
        keys={k: plain.lower().count(k.lower()) for k in ["page charge","acceptance rate","APC","article processing","Guide for Authors","impact factor","journal of epidemiology","manuscriptcentral","3,500","3500"]}
        res.append(dict(url=u,code=code,final=final,bytes=len(b),sha=h,ct=ct,sec=round(time.time()-t0,1),keys=keys,snippet=plain[:260]))
        open(os.path.join(out_dir, re.sub(r"[^A-Za-z0-9]+","_",u)[:80]+".bin"),"wb").write(b)
    except Exception as e:
        res.append(dict(url=u,error=repr(e)[:200],sec=round(time.time()-t0,1)))
for r in res: print(json.dumps(r,ensure_ascii=False))
json.dump(res, open(os.path.join(out_dir,"probe_result.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=1)
