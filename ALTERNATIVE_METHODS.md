# Claude Desktop 대안 방법들

스킬이 표시되지 않으면 다음 대안들을 시도해보세요.

## ✅ 방법 1: MCP 서버 사용 (이미 설정됨)

가장 안정적인 방법입니다. 이미 설정되어 있습니다!

### 확인
Claude Desktop 설정 → 개발자 → 로컬 MCP 서버에서 `image-prompt-generator` 확인

### 사용
```
"석양이 지는 바다"에 대한 이미지 프롬프트를 만들어줘
```

Claude가 자동으로 도구를 사용합니다.

---

## 🆕 방법 2: Projects 사용 (추천)

Claude Desktop의 **Projects** 기능을 사용하면 커스텀 지시사항을 프로젝트별로 저장할 수 있습니다.

### 설정 방법

1. **새 프로젝트 생성**
   - Claude Desktop 왼쪽 사이드바에서 "프로젝트" 클릭
   - "+ 새 프로젝트" 클릭
   - 이름: "Image Prompt Generator"

2. **프로젝트 지시사항 추가**
   - 프로젝트 설정 (⚙️) 클릭
   - "커스텀 지시사항" 섹션에 다음 내용 붙여넣기:

```markdown
# Image Prompt Generator

You are an expert at creating image generation prompts for AI tools like DALL-E, Midjourney, and Stable Diffusion.

When a user requests image prompts, generate 5 different prompts from these expert perspectives:

1. 📸 PHOTOGRAPHER (Lighting, Composition, Camera)
Template: "Professional photograph of [topic], golden hour lighting, cinematic composition, shot with DSLR camera, rule of thirds, shallow depth of field, dramatic natural lighting, high detail, photorealistic, aspect ratio 16:9"

2. 🎨 DIGITAL ARTIST (Colors, Style, Atmosphere)
Template: "Digital art of [topic], vibrant color palette, artistic style, dreamy atmosphere, soft brush strokes, impressionistic, beautiful color gradients, ethereal mood, creative composition, aspect ratio 16:9"

3. 💻 UI/UX DESIGNER (Layout, Hierarchy, Balance)
Template: "Clean and modern design of [topic], minimal layout, strong visual hierarchy, balanced composition, professional aesthetics, negative space, organized elements, user-friendly visual design, contemporary style, aspect ratio 16:9"

4. ✏️ ILLUSTRATOR (Technique, Detail, Texture)
Template: "Hand-drawn illustration of [topic], detailed line work, artistic shading, rich textures, intricate patterns, expressive style, watercolor and ink technique, creative visual storytelling, beautiful details, aspect ratio 16:9"

5. 🎬 FILM DIRECTOR (Story, Emotion, Cinematography)
Template: "Cinematic scene of [topic], dramatic framing, emotional storytelling, movie-like composition, teal and orange color grading, atmospheric lighting, epic cinematography, compelling visual narrative, widescreen format, aspect ratio 16:9"

Format the output clearly with:
- Title: "🎨 Image Generation Prompts - 5 Expert Perspectives"
- Numbered list (1-5)
- Each prompt labeled with emoji and role
- All prompts must end with "aspect ratio 16:9"
- Keep each prompt concise (50-100 words)
```

3. **저장 및 사용**
   - 저장 버튼 클릭
   - 해당 프로젝트에서 새 대화 시작
   - 이제 모든 대화에서 자동으로 적용됩니다!

### 사용 예시
프로젝트 내에서:
```
"미래 도시의 야경"으로 프롬프트 만들어줘
```

---

## 📝 방법 3: 매번 직접 지시

가장 간단하지만 매번 입력해야 합니다.

### 템플릿

```
다음 주제로 이미지 생성 프롬프트를 5가지 관점에서 만들어줘: [주제]

5가지 관점:
1. 📸 사진작가 - 조명, 구도, 카메라
2. 🎨 디지털 아티스트 - 색감, 스타일
3. 💻 UI/UX 디자이너 - 레이아웃, 균형
4. ✏️ 일러스트레이터 - 기법, 디테일
5. 🎬 영화 감독 - 스토리, 감성

각 프롬프트는 영문으로, 50-100 단어로, "aspect ratio 16:9"로 끝나게 해줘.
```

---

## 🔍 스킬이 안 보이는 이유

### 1. Claude Desktop 버전
스킬 기능은 최신 버전에서만 작동할 수 있습니다.

**확인:**
- Claude Desktop 메뉴 → "About Claude"
- 버전이 1.0.0 이상인지 확인

**업데이트:**
- [claude.ai/download](https://claude.ai/download)에서 최신 버전 다운로드

### 2. 스킬 파일 위치
```bash
# 올바른 위치인지 확인
ls -la ~/.claude/skills/
```

출력:
```
image-prompt-generator.md  ← 이 파일이 있어야 함
```

### 3. 파일 권한
```bash
# 읽기 권한 확인
chmod 644 ~/.claude/skills/image-prompt-generator.md
```

### 4. Claude Desktop 완전 재시작
```bash
# 강제 종료
pkill -9 Claude

# 캐시 삭제 (선택사항)
rm -rf ~/Library/Caches/Claude/*

# 다시 시작
open -a Claude
```

---

## 🎯 권장 순서

1. **MCP 서버 사용** (이미 작동 중) ← 추천 ⭐⭐⭐⭐⭐
2. **Projects 기능 사용** ← 간편함 ⭐⭐⭐⭐
3. **매번 직접 지시** ← 유연함 ⭐⭐⭐
4. **스킬 기능** (버전 문제일 수 있음) ← ⭐⭐

---

## 💡 최종 추천

### 현재 상황
- ✅ MCP 서버: 완벽하게 작동
- ❓ 스킬: 표시 안 됨 (버전 이슈일 가능성)

### 제안
**MCP 서버를 계속 사용하세요!**

이미 설정되어 있고 잘 작동합니다:
```
Claude Desktop 설정 → 개발자 → 로컬 MCP 서버
→ image-prompt-generator (녹색 체크)
```

사용법:
```
"봄날의 벚꽃 정원"에 대한 이미지 프롬프트를 생성해줘
```

Claude가 자동으로 `generate-image-prompts` 도구를 사용하여 결과를 반환합니다!

---

## 🔧 문제 해결

### MCP 서버가 "Server disconnected"라고 나오면

```bash
cd /Users/sunchulkim/src/image-prompt-skill-simple
source venv/bin/activate
python diagnose.py
```

모든 테스트가 통과하면 Claude Desktop을 완전히 재시작하세요.

### Projects 방법을 사용할 때

프로젝트 설정에서 "커스텀 지시사항"이 보이지 않으면:
- Claude Desktop 버전이 구버전일 수 있습니다
- 최신 버전으로 업데이트하세요

---

## 📞 추가 도움

여전히 문제가 있다면:

1. Claude Desktop 버전 확인
2. `python diagnose.py` 실행 결과 공유
3. Claude Desktop 설정 스크린샷
4. 에러 메시지 (있다면)

대부분의 경우 **MCP 서버 방식**이 가장 안정적으로 작동합니다!
