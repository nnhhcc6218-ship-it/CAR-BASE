import json, sys, urllib.request, re, ssl, os
from concurrent.futures import ThreadPoolExecutor
R=json.load(open(sys.argv[1])); OUT=sys.argv[2]
NAMES=["봄스퍼","솜아빠","세린이","차닦아리","아이엠의 5분컷","희루","더차힐링","강창덕","광박증환자","퓨어샤인","태인디테일링","광택장인","버블샷","크리스탈 디테일링","광벤져스","라이너스","샤인프릭","오염도tv","83디테일","도와줘, 에바맨","수도광택사령부","모터쿠마","엑시멈","오토라이프","차반손","케어스tv","세차요정"]
sel=[(cid,r["name"]) for cid,r in R.items() if any(n in r["name"] for n in NAMES)]
ctx=ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
def one(x):
    cid,name=x
    try:
        req=urllib.request.Request(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}",headers={"User-Agent":"Mozilla/5.0"})
        xml=urllib.request.urlopen(req,context=ctx,timeout=30).read().decode()
        ent=re.findall(r"<entry>.*?<title>(.*?)</title>.*?<published>(.*?)</published>.*?<media:statistics views=\"(\d+)\"",xml,re.S)
        return cid,name,ent
    except Exception as e: return cid,name,str(e)
res={}
with ThreadPoolExecutor(6) as ex:
    for cid,name,ent in ex.map(one,sel):
        res[cid]={"name":name,"feed":ent}
        if isinstance(ent,str): print("##",name,"ERR",ent); continue
        print(f"## {name} | n={len(ent)} | newest {ent[0][1][:10] if ent else '-'} | oldest-in-feed {ent[-1][1][:10] if ent else '-'}")
        for t,p,v in ent[:4]: print(f"   {p[:10]} {int(v):>8} {t[:60]}")
json.dump(res,open(OUT,"w"),ensure_ascii=False)
