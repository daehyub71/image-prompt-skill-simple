# 🎯 skill-creator 사용 가이드

## 📋 준비물
- Claude Desktop (실행 중)
- skill-creator 스킬 활성화됨 (스크린샷에서 확인됨 ✅)

## 🚀 5단계 가이드

### 1단계: skill-creator 활성화 확인
Claude Desktop 설정(⌘+,) → 기능 → 스킬에서 **skill-creator**가 **ON**(파란색)인지 확인

✅ 스크린샷에서 이미 활성화되어 있는 것 확인!

### 2단계: 새 대화 시작
Claude Desktop에서 **새 대화**를 시작하세요.

### 3단계: 다음 프롬프트 복사 & 붙여넣기

```
Create a new skill called "image-prompt-generator".

**Skill Purpose:**
Generate professional image generation prompts for AI tools (DALL-E, Midjourney, Stable Diffusion) from 5 expert perspectives, all optimized for 16:9 aspect ratio.

**When to use this skill:**
When users ask to create image prompts, need visualization ideas, or want multiple perspectives on a topic for image generation.

**How it works:**
Generate 5 prompts from these expert personas:

1. 📸 **Photographer** - Lighting, camera angles, composition
   Template: "Professional photograph of [topic], golden hour lighting, cinematic composition, DSLR camera, rule of thirds, shallow depth of field, dramatic natural lighting, high detail, photorealistic, aspect ratio 16:9"

2. 🎨 **Digital Artist** - Colors, artistic style, atmosphere
   Template: "Digital art of [topic], vibrant color palette, artistic style, dreamy atmosphere, soft brush strokes, impressionistic, beautiful color gradients, ethereal mood, creative composition, aspect ratio 16:9"

3. 💻 **UI/UX Designer** - Layout, hierarchy, modern design
   Template: "Clean and modern design of [topic], minimal layout, strong visual hierarchy, balanced composition, professional aesthetics, negative space, organized elements, user-friendly visual design, contemporary style, aspect ratio 16:9"

4. ✏️ **Illustrator** - Techniques, textures, details
   Template: "Hand-drawn illustration of [topic], detailed line work, artistic shading, rich textures, intricate patterns, expressive style, watercolor and ink technique, creative visual storytelling, beautiful details, aspect ratio 16:9"

5. 🎬 **Film Director** - Cinematography, storytelling, emotion
   Template: "Cinematic scene of [topic], dramatic framing, emotional storytelling, movie-like composition, teal and orange color grading, atmospheric lighting, epic cinematography, compelling visual narrative, widescreen format, aspect ratio 16:9"

**Output format:**
```
🎨 Image Generation Prompts - 5 Expert Perspectives

1. 📸 PHOTOGRAPHER
[prompt with aspect ratio 16:9]

2. 🎨 DIGITAL ARTIST
[prompt with aspect ratio 16:9]

3. 💻 UI/UX DESIGNER
[prompt with aspect ratio 16:9]

4. ✏️ ILLUSTRATOR
[prompt with aspect ratio 16:9]

5. 🎬 FILM DIRECTOR
[prompt with aspect ratio 16:9]

💡 Tip: Copy any prompt to your favorite AI image generator!
```

**Rules:**
- Each prompt 50-100 words
- All prompts in English
- Always end with "aspect ratio 16:9"
- Use professional terminology
- Keep consistent quality

**Example:**
User: "Create prompts for 석양이 지는 바다"
→ Generate 5 prompts about "sunset over the ocean" using the templates above
```

### 4단계: Enter 누르기
skill-creator가 스킬 파일을 생성합니다.

### 5단계: Claude Desktop 재시작
```bash
# 터미널에서:
pkill -9 Claude
open -a Claude
```

### 6단계: 스킬 확인
설정 → 기능 → 스킬에서 **image-prompt-generator**가 나타나는지 확인!

### 7단계: 사용해보기!
새 대화에서:
```
"석양이 지는 바다"에 대한 이미지 프롬프트를 만들어줘
```

---

## ✅ 예상 결과

skill-creator가 다음과 같이 응답할 것입니다:
```
✓ 스킬 'image-prompt-generator'를 생성했습니다.
  위치: ~/.claude/skills/image-prompt-generator.md

Claude Desktop을 재시작하면 새 스킬을 사용할 수 있습니다.
```

---

## 🔍 확인 방법

스킬이 제대로 생성되었는지 확인:
```bash
# 터미널에서:
ls -la ~/.claude/skills/
cat ~/.claude/skills/image-prompt-generator.md | head -20
```

---

## ⚠️ 문제 해결

### skill-creator가 응답하지 않으면
1. skill-creator가 **활성화**(파란색)되어 있는지 다시 확인
2. Claude Desktop 재시작
3. 새 대화에서 다시 시도

### 스킬이 생성되었지만 보이지 않으면
1. Claude Desktop 완전히 재시작
2. 설정에서 스킬 섹션 새로고침
3. 스킬 파일 권한 확인:
   ```bash
   chmod 644 ~/.claude/skills/image-prompt-generator.md
   ```

### skill-creator가 없다면
Claude Desktop 버전이 구버전일 수 있습니다. 대신:
- **MCP 서버 사용** (이미 작동 중)
- 또는 **Projects 방법** 사용

---

## 💡 팁

- skill-creator는 Anthropic 공식 도구입니다
- 프롬프트가 길어도 괜찮습니다 - 자세할수록 좋습니다
- 생성된 스킬은 나중에 수정할 수 있습니다

---

## 🎉 완료!

이제 스크린샷의 다른 스킬들처럼 **image-prompt-generator**가 스킬 목록에 나타날 것입니다!

파일 위치:
- 프롬프트: `/Users/sunchulkim/src/image-prompt-skill-simple/SKILL_CREATOR_SIMPLE.md`
- 이 가이드: `/Users/sunchulkim/src/image-prompt-skill-simple/HOW_TO_USE_SKILL_CREATOR.md`
