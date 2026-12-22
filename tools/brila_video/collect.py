import json, subprocess, sys, collections
from concurrent.futures import ThreadPoolExecutor
OUT=sys.argv[1]
KW=["자동차 광택","광택 전후","유리막코팅","실내크리닝","에바크리닝","특수세차","디테일링 세차","세차 쇼츠","디테일링샵","차량 실내세차","구토 세차","에어컨 냄새 에바","손세차 디테일링"]
def run(q):
    try:
        r=subprocess.run(["python3","-m","yt_dlp","--flat-playlist","-J",q],capture_output=True,text=True,timeout=240)
        return json.loads(r.stdout).get("entries",[])
    except Exception as e: return []
qs=[f"ytsearch50:{k}" for k in KW]+[f"ytsearchdate50:{k}" for k in KW]
ch=collections.defaultdict(lambda:{"name":"","hits":0,"views":[]})
with ThreadPoolExecutor(6) as ex:
    for es in ex.map(run,qs):
        for e in es:
            cid=e.get("channel_id")
            if not cid: continue
            c=ch[cid]; c["name"]=e.get("channel") or c["name"]; c["hits"]+=1; c["views"].append(e.get("view_count") or 0)
json.dump(ch,open(OUT,"w"),ensure_ascii=False)
print(len(ch),"channels")
for cid,c in sorted(ch.items(),key=lambda x:-x[1]["hits"])[:40]: print(c["hits"],c["name"],max(c["views"]))
