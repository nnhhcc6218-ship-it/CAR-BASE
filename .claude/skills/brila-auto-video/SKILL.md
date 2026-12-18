---
name: brila-auto-video
description: 브릴라 코리아 팀명지(부산 강서구 명지) 사장님이 시공 사진·영상을 보내면 묻지 않고 바로 인스타 릴스 + 유튜브 쇼츠 + 유튜브 가로 영상 + 썸네일 + 게시글을 한 번에 제작한다. 사진/영상 첨부, "영상 만들어줘", "릴스", "쇼츠", "유튜브 올릴 거" 요청에 사용.
---

# 브릴라 자동 영상 제작 (상시 규칙)

사장님이 사진·영상을 보내면 **이 세트를 기본으로 전부 만든다.** 추가로 묻지 말고 만들고, 모르는 사실만 마지막에 확인 질문으로 남긴다. "더 보낼게"라고 하면 받은 것만 분류해 두고 기다린다.

## 산출물 (output/ 폴더, 영문 파일명)
1. `*_reels.mp4` 1080x1920, 25~45초, 20MB 이하. 엔딩: DM "견적" + @brila_team_myeongji
2. `*_shorts.mp4` 같은 영상, 엔딩만 "예약 010.8543.1575 + 구독하고 다음 작업 보기"
3. `*_youtube.mp4` 1920x1080, 60~90초, 하단 자막 + 왼쪽 위 BEFORE/PROCESS/AFTER 칩
4. 썸네일 2장: 릴스용(증거 장면 확대 + 빨간 동그라미 + 찜찜한 사실 한 줄 + 결과 장면), 유튜브용 1280x720(큰 2줄 문구 + 증거 사진 타일 3장 + 하단 브랜드 띠)
5. `*_posts.txt`: 인스타 캡션(+첫 댓글 고정), 쇼츠 제목·설명, 유튜브 제목·설명·챕터(각 10초 이상)·태그

**사장님 지시(2026-12-18): 영상을 만들 때마다 제목 · 게시글 · 태그를 항상 같이 만든다.** 영상 하나만 요청해도, 다시 만들기·수정 요청이어도 예외 없음. `*_posts.txt` 파일로 저장하고, 답변 본문에도 제목 · 게시글 · 태그를 바로 복사할 수 있게 보여 준다.

## 구성 순서
BEFORE(첫 프레임부터 훅 자막) → PROCESS → AFTER 드롭(흰 플래시 + 1.14배 펀치 + 비트 드롭) → BEFORE/AFTER 분할 비교 → 엔딩.
컷은 4초 이하, 자막 카드는 6단어 이하. 세로 영상 글자는 y 230~1440, 오른쪽 230px 비움.

## 제목·훅 공식 (2026-12 채널 분석에서 검증)
- 사연 + 숫자: "반 년 방치한 ○○, ○시간 만에 살렸습니다"
- 남들이 못 한 것: "다른 곳에서 못 잡은 냄새, 원인은 여기였습니다"
- 비교·검증: "3만원 vs 30만원", "1년 써보고 검증"
- 상식 뒤집기: "유리막코팅 하면 세차 끝? 아닙니다"
- 제목은 문장으로. 해시태그만으로 된 제목 금지(채널에서 66~120회로 실패 확인).
- 이 채널에서 가장 강한 주제: 에어컨 냄새·에바(내시경, 세척수 컵), 사연 있는 오염 차(구토, 방치).

## 사실 규칙 (어기지 말 것)
- 사장님이 말하지 않은 사실(입고 사유, 경과 기간, 작업 공정, 차종 세부)은 쓰지 않는다. 차종이 애매하면 확인된 부분만 쓰고 질문한다. (예: GLS/GLE → "벤츠 350d 쿠페")
- 번호판·차대번호는 흐리게 처리하거나 잘라낸다.
- 가격은 사장님이 준 값만. 조회수·후기 수치 지어내기 금지.
- 캡션 끝 두 줄: "📩 DM으로 연식 · 차종 보내주시면 견적 보내드려요." + 해시태그 정확히 3개 `#부산명지세차 #광택 #브릴라코리아팀명지`

## 연락처
브릴라 코리아 팀명지 / 부산 강서구 명지동 / 예약 010.8543.1575 / 인스타 @brila_team_myeongji / 블로그 blog.naver.com/hcn6218 / 오시는 길 naver.me/5BkSkvtD / 유튜브 @youselfcar81

## 도구 (tools/brila_video/)
- `gle_render.py` 세로/가로 렌더러(사진·영상·내시경·분할 비교·엔딩). `python3 gle_render.py <scratch> v|h ig|yt out.mp4`. 장면 목록 VSEG/HSEG와 PH(사진 id)만 바꿔 재사용.
- `music_p.py out.wav <길이> <드롭초> <엔딩초>` 저작권 없는 자체 음악(120BPM).
- 글꼴: Google Fonts CSS(`fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@700;900`)에서 ttf 주소를 받아 scratch/fonts/nkr700.ttf, nkr900.ttf로 저장.
- 원본 영상은 `ffmpeg -an -c:v libx264 -crf 18 -r 30`으로 H.264 변환 후 프레임 추출.
- 최종 인코딩: 세로 `-b:v 3600k -maxrate 4500k`(20MB 이하), 오디오 `loudnorm=I=-14:TP=-1.5`.
- 채널 분석: `collect.py`, `stats.py`, `rss.py`(yt-dlp + RSS). 이 환경에서 www.youtube.com 접속 허용됨.
## 나레이션 (기본: 모든 영상에 넣는다)
- **기본 음성 = MeloTTS 한국어 여성 목소리**(무료, MIT). 사장님이 2026-12-04 "앞으로 모든 영상 이 음성으로" 지정. Higgsfield는 사장님이 따로 요청할 때만.
- 대본: 장면 구간마다 1줄, 구간 길이 × 약 5음절/초 이내. 속도 1.2, 앞뒤 무음 제거 후 구간보다 길면 atempo 최대 1.12, 그래도 넘치면 문장을 줄여 다시 생성. 실제 사실만, 마지막 줄은 브랜드 CTA.
- 믹싱: adelay로 구간 시작에 배치 → 음악 volume 0.6 + sidechaincompress(threshold 0.03, ratio 8) → loudnorm I=-14. 영상은 -c:v copy.
- 설치 (새 작업창마다, scratch에): `apt-get install -y mecab libmecab-dev mecab-ipadic-utf8` → `python3.11 -m venv venv11` → `pip install torch torchaudio`(PyPI; download.pytorch.org는 막힘) → `pip install git+https://github.com/myshell-ai/MeloTTS.git` → `python -m unidic download` → `NLTK_ALLOW_PROXIED_URLOPEN=1 python -c "import nltk;[nltk.download(r) for r in ['cmudict','averaged_perceptron_tagger','averaged_perceptron_tagger_eng']]"`
- 실행: `HF_HUB_DISABLE_XET=1 python tools/brila_video/narrate.py <out폴더> 1.2` (LINES만 영상에 맞게 수정). 환경 허용 주소: huggingface.co, cdn-lfs.huggingface.co, cdn-lfs.hf.co, cas-bridge.xethub.hf.co, us.aws.cdn.hf.co, cas-server.xethub.hf.co.
- 설치가 막히면 우회하지 말고 멈춘 뒤 사장님께 알린다(모드를 Accept edits로 바꾸면 허용 창이 뜸).
- 결과 보낼 때 "PPF 같은 영어 약자 발음 확인" 요청. 이상하면 한글 표기(피피에프)로 다시 생성.

## 자동 업로드 (제작 끝나면 바로)
- 사장님 지시(2026-12-08): 세로 영상은 인스타 릴스 · 유튜브 쇼츠 · 틱톡에 동시에 자동 업로드.
- 경로: Higgsfield `media_upload` → curl PUT(upload.higgsfield.ai, 허용됨) → `media_confirm` → 공개 URL(d2ol7oe51mr4n9.cloudfront.net)
  → Metricool `createScheduledPost` (blogId **8106122**, timezone Asia/Seoul), providers = instagram(REEL) + youtube(short) (+ tiktok 연결되면 추가).
- youtubeData: title(쇼츠 제목 + #shorts), type "short", madeForKids false, category AUTOS_VEHICLES, tags. instagramData: type REEL. tiktokData: title, privacyOption PUBLIC_TO_EVERYONE.
- 시간: 사장님이 안 정하면 `getBestTimeToPostByNetwork`로 고르고, 같은 날 영상끼리 겹치지 않게.
- 발행 방식: 사장님이 계정 확인을 끝내기 전(아래)에는 draft:true로 저장하고 Metricool 플래너 링크를 보낸다. 확인 후에는 autoPublish:true 예약 발행.
- 확인 필요: Metricool에 연결된 인스타는 brila_korea_team_myeongji, 사장님이 준 주소는 brila_team_myeongji. 같은 계정인지 확인 전까지 자동 발행 금지.
- 틱톡: Metricool 브랜드에 아직 미연결. 사장님이 Metricool에서 TikTok 연결하면 providers에 추가.
- 가로 롱폼은 같은 방식으로 youtube type "video" 단독 예약.
