import json, subprocess, sys, statistics
from concurrent.futures import ThreadPoolExecutor
C=json.load(open(sys.argv[1])); OUT=sys.argv[2]
sel=[cid for cid,c in C.items() if c["hits"]>=2 or max(c["views"])>=20000]
def tab(cid,t):
    try:
        r=subprocess.run(["python3","-m","yt_dlp","--flat-playlist","--playlist-end","30","-J",f"https://www.youtube.com/channel/{cid}/{t}"],capture_output=True,text=True,timeout=180)
        d=json.loads(r.stdout); return d.get("channel_follower_count"), [e.get("view_count") for e in d.get("entries",[]) if e.get("view_count") is not None], [e.get("id") for e in d.get("entries",[])]
    except Exception: return None,[],[]
def one(cid):
    s1,v1,i1=tab(cid,"shorts"); s2,v2,i2=tab(cid,"videos")
    subs=s1 or s2
    return cid,{"name":C[cid]["name"],"subs":subs,"shorts":v1,"videos":v2,"sid":i1[:1],"vid":i2[:1]}
res={}
with ThreadPoolExecutor(8) as ex:
    for cid,r in ex.map(one,sel): res[cid]=r
json.dump(res,open(OUT,"w"),ensure_ascii=False); print(len(sel),"done")
