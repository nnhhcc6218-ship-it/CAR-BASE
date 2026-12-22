import sys, os, subprocess, json
from melo.api import TTS

OUT = sys.argv[1]
SPEED = float(sys.argv[2]) if len(sys.argv) > 2 else 1.2
LINES = [
    (1.5, 7.4, "스포티지 운전석 도어, 몰딩까지 긁혔습니다. 도색 없이 될까요?"),
    (7.5, 11.4, "클리어코트 안쪽 긁힘이면, 광택으로 살립니다."),
    (11.5, 13.4, "세차, 광택, PPF 순서."),
    (13.5, 20.9, "몰딩은 마스킹으로 보호하고, 긁힌 곳마다 컴파운드. 주변 광까지 맞춰야 티가 안 납니다."),
    (21.0, 26.9, "도어 엣지엔 PPF까지. 긁힘 자국, 이렇게 지워졌습니다."),
    (27.0, 32.0, "도색 전에 먼저 보내주세요. 브릴라 코리아 팀명지."),
]
os.makedirs(OUT, exist_ok=True)
tts = TTS(language="KR", device="cpu")
spk = tts.hps.data.spk2id["KR"]
TRIM = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
plan = []
for i, (s, e, text) in enumerate(LINES):
    raw = f"{OUT}/v{i}_raw.wav"; cut = f"{OUT}/v{i}.wav"
    tts.tts_to_file(text, spk, raw, speed=SPEED, quiet=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", TRIM, cut], check=True)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cut]).decode())
    slot = e - s
    plan.append({"i": i, "start": s, "slot": round(slot, 2), "dur": round(d, 2), "fits": d <= slot, "text": text})
json.dump(plan, open(f"{OUT}/plan.json", "w"), ensure_ascii=False, indent=1)
for p in plan:
    print(p)
