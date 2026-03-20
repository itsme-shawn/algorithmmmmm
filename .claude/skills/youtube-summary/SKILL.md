---
name: youtube-summary
description: "YouTube 영상을 분석하고 핵심 내용을 요약한다. 유저가 YouTube URL 또는 video ID를 제공하고 영상 요약, 강의 분석, 핵심 내용 정리, 학습 자료 생성, 타임라인 스크린샷 캡쳐를 원할 때 사용. MCP youtube-transcript 도구는 [object Object]를 반환하는 버그가 있으므로 반드시 이 스킬의 스크립트를 사용할 것."
---

# YouTube Summary

## 스크립트 목록

| 스크립트 | 역할 |
|----------|------|
| `fetch_transcript.py` | 자막 가져오기 (텍스트 or JSON+타임스탬프) |
| `capture_screenshots.py` | 지정 타임스탬프에서 프레임 캡쳐 (yt-dlp + ffmpeg) |

---

## 워크플로우

### 기본 (요약/강의자료)

1. `fetch_transcript.py`로 자막 가져오기
2. 자막 분석 → 핵심 내용 추출
3. 목적에 맞는 형식으로 출력

### 스크린샷 포함

1. `fetch_transcript.py --json`으로 타임스탬프 포함 자막 가져오기
2. 자막 분석 → 섹션 경계/핵심 장면 타임스탬프 특정
3. `capture_screenshots.py`로 해당 타임스탬프 프레임 캡쳐
4. 스크린샷을 마크다운에 삽입하여 출력

---

## Step 1: 자막 가져오기

```bash
# 일반 텍스트 (요약용)
python3 ~/.claude/skills/youtube-summary/scripts/fetch_transcript.py <URL_or_video_id> [lang]

# JSON + 타임스탬프 (스크린샷 연동용)
python3 ~/.claude/skills/youtube-summary/scripts/fetch_transcript.py <URL_or_video_id> [lang] --json
```

- `lang` 기본값 `ko`. 자동 폴백: `ko → en → a.ko → a.en`
  - `ko`, `en`: 수동 업로드 자막
  - `a.ko`, `a.en`: YouTube 자동생성(ASR) 자막

---

## Step 2: 스크린샷 캡쳐

```bash
python3 ~/.claude/skills/youtube-summary/scripts/capture_screenshots.py <URL_or_video_id> <output_dir> <t1> [t2 t3 ...]
```

- 타임스탬프 형식: 초(`90`), `MM:SS`(`1:30`), `HH:MM:SS`(`0:01:30`) 모두 허용
- 전체 영상 다운로드 없이 스트림 URL + ffmpeg seek으로 처리 → 빠름
- 출력 파일명: `screenshot_01m30s.jpg` 형식 자동 생성

**예시:**
```bash
python3 ~/.claude/skills/youtube-summary/scripts/capture_screenshots.py vOqtJotB5Ps ./screenshots 30 90 1:30 3:00
```

---

## Step 3: 목적별 출력 형식

| 요청 유형 | 출력 형식 |
|----------|----------|
| 요약해줘 / 정리해줘 | 섹션별 bullet point 요약 |
| 강의자료 만들어줘 | 개념 설명 + 코드 예시 + 핵심 정리 마크다운 |
| 스크린샷 포함해줘 | 섹션마다 대표 프레임 캡쳐 + 내용 설명 |
| 공부하고 싶어 | 개념 설명 + 예제 문제 + Q&A 형식 |
| 번역해줘 | 원문 구조 유지하며 한국어/영어 번역 |
| 노트 만들어줘 | 타임라인 기반 필기 노트 |
| 파일로 저장해줘 | 마크다운 파일로 저장 (파일명 자동 생성) |

---

## 유즈케이스별 예시 프롬프트

### 기본 요약
```
https://www.youtube.com/watch?v=VIDEO_ID 요약해줘
```

### 스크린샷 포함 강의자료
```
https://www.youtube.com/watch?v=VIDEO_ID 스크린샷 포함해서 강의자료 만들어줘
```

### 마크다운 파일로 저장
```
https://www.youtube.com/watch?v=VIDEO_ID 요약해서 마크다운 파일로 저장해줘
```

파일명은 영상 주제 기반으로 자동 생성. 예: `BFS_그래프탐색_정리.md`

### 특정 주제 중심 추출
```
https://www.youtube.com/watch?v=VIDEO_ID 에서 시간복잡도 관련 내용만 뽑아줘
```

### 영어 영상 한국어 요약
```
https://www.youtube.com/watch?v=VIDEO_ID 한국어로 요약해줘
```

### 여러 영상 일괄 처리
```
아래 영상들 각각 요약해서 개별 파일로 저장해줘
https://www.youtube.com/watch?v=ID1
https://www.youtube.com/watch?v=ID2
https://www.youtube.com/watch?v=ID3
```

---

## 마크다운 파일 출력 구조 (기본 템플릿)

```markdown
# [영상 제목]

> 출처: [채널명]
> URL: [원본 URL]
> 정리일: [날짜]

## 핵심 요약
[3~5줄 요약]

## 주요 포인트
- 포인트 1
- 포인트 2
- 포인트 3

## 상세 내용

### [섹션 1 제목]
![00m30s](./screenshots/screenshot_00m30s.jpg)
[내용]

### [섹션 2 제목]
![01m30s](./screenshots/screenshot_01m30s.jpg)
[내용]

## 용어 정리
| 용어 | 설명 |
|------|------|
| 용어1 | 설명1 |
```

스크린샷 없는 요청이면 이미지 라인을 생략한다.

---

## 주의사항

- 자동생성(ASR) 자막은 띄어쓰기/문장 경계가 부정확할 수 있음 → 문맥으로 보완
- 수동/자동생성 자막 모두 없는 경우 에러 반환 (음악 영상, 크리에이터가 자막 비활성화, 신규 업로드 직후 등)
- 스크린샷 기능은 `yt-dlp`와 `ffmpeg` 필요 (`brew install yt-dlp ffmpeg`)
- `youtube-transcript-api` 미설치 시 스크립트가 자동으로 pip install 실행
