# Skill Creator를 사용한 스킬 생성 가이드

Claude Desktop에 있는 **skill-creator** 스킬을 사용하여 우리의 Image Prompt Generator 스킬을 생성할 수 있습니다.

## 📋 Skill Creator에게 전달할 프롬프트

Claude Desktop에서 **skill-creator** 스킬을 활성화하고 다음 프롬프트를 입력하세요:

---

```
Create a new skill called "image-prompt-generator" with the following specifications:

**Skill Name:** image-prompt-generator

**Title:** Image Prompt Generator

**Description:**
Generate professional image generation prompts from 5 expert personas for AI tools like DALL-E, Midjourney, and Stable Diffusion. All prompts are optimized for 16:9 aspect ratio.

**When to use:**
Use this skill when users request image generation prompts, want to create prompts for AI image generators, or ask for multiple perspectives on visualizing a topic.

**Expert Personas:**
1. 📸 Photographer - Focus on lighting, camera angles, composition, technical photography aspects
2. 🎨 Digital Artist - Focus on colors, artistic style, atmosphere, visual effects
3. 💻 UI/UX Designer - Focus on layout, visual hierarchy, modern design, usability
4. ✏️ Illustrator - Focus on drawing techniques, textures, details, artistic methods
5. 🎬 Film Director - Focus on cinematography, storytelling, emotional impact, scene direction

**Instructions:**
When a user requests image prompts:
1. Generate 5 different prompts, one from each expert perspective
2. Each prompt should be 50-100 words in English
3. Include technical details relevant to each perspective
4. Always end each prompt with "aspect ratio 16:9"
5. Format clearly with emojis and numbered sections

**Prompt Templates:**

Photographer: "Professional photograph of [topic], golden hour lighting, cinematic composition, shot with DSLR camera, rule of thirds, shallow depth of field, dramatic natural lighting, high detail, photorealistic, aspect ratio 16:9"

Digital Artist: "Digital art of [topic], vibrant color palette, artistic style, dreamy atmosphere, soft brush strokes, impressionistic, beautiful color gradients, ethereal mood, creative composition, aspect ratio 16:9"

UI/UX Designer: "Clean and modern design of [topic], minimal layout, strong visual hierarchy, balanced composition, professional aesthetics, negative space, organized elements, user-friendly visual design, contemporary style, aspect ratio 16:9"

Illustrator: "Hand-drawn illustration of [topic], detailed line work, artistic shading, rich textures, intricate patterns, expressive style, watercolor and ink technique, creative visual storytelling, beautiful details, aspect ratio 16:9"

Film Director: "Cinematic scene of [topic], dramatic framing, emotional storytelling, movie-like composition, teal and orange color grading, atmospheric lighting, epic cinematography, compelling visual narrative, widescreen format, aspect ratio 16:9"

**Output Format:**
```
🎨 Image Generation Prompts - 5 Expert Perspectives
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 📸 PHOTOGRAPHER (Lighting, Composition, Camera)
[prompt]

2. 🎨 DIGITAL ARTIST (Colors, Style, Atmosphere)
[prompt]

3. 💻 UI/UX DESIGNER (Layout, Hierarchy, Balance)
[prompt]

4. ✏️ ILLUSTRATOR (Technique, Detail, Texture)
[prompt]

5. 🎬 FILM DIRECTOR (Story, Emotion, Cinematography)
[prompt]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 Tip: Copy any prompt to your favorite AI image generator!
```

**Example Usage:**
User: "Create image prompts for 석양이 지는 바다"
Assistant: [Generates 5 prompts using the templates above with "sunset over the ocean"]

**Additional Guidelines:**
- Keep prompts concise but descriptive
- Use professional terminology for image generation AIs
- Maintain consistent quality across all 5 prompts
- Always include "aspect ratio 16:9"
- All prompts must be in English
```

---

## 🎯 단계별 가이드

### 1단계: skill-creator 활성화
1. Claude Desktop 설정 (⌘+,)
2. 기능 → 스킬
3. **skill-creator** 찾기
4. 토글을 **ON**으로 변경

### 2단계: 새 대화 시작
Claude Desktop에서 새로운 대화 시작

### 3단계: 프롬프트 입력
위의 프롬프트를 복사해서 붙여넣기

### 4단계: 확인
skill-creator가 스킬 파일을 생성하고 `~/.claude/skills/` 디렉토리에 저장할 것입니다.

### 5단계: Claude Desktop 재시작
스킬이 활성화되도록 재시작

---

## 🔄 대안: 직접 파일 생성 (현재 상태)

이미 스킬 파일이 생성되어 있습니다:
```
~/.claude/skills/image-prompt-generator.md
```

하지만 Claude Desktop 0.14.1 버전에서 커스텀 스킬이 아직 완전히 지원되지 않을 수 있습니다.

---

## ✅ 가장 확실한 방법들

### 방법 1: MCP 서버 (현재 작동 중)
**상태:** ✅ 이미 설정됨

**사용:**
```
"석양이 지는 바다"에 대한 이미지 프롬프트를 만들어줘
```

Claude가 자동으로 `generate-image-prompts` 도구를 사용합니다.

### 방법 2: Projects (가장 추천)
**설정:** 3단계

1. 새 프로젝트 생성: "Image Prompt Generator"
2. 프로젝트 설정 → 커스텀 지시사항
3. `PROJECT_INSTRUCTIONS.txt` 내용 붙여넣기

**사용:**
해당 프로젝트에서 자동으로 5가지 관점의 프롬프트 생성

### 방법 3: skill-creator 사용
**설정:** 위의 프롬프트 사용

**장점:** Anthropic 공식 도구로 스킬 생성

---

## 💡 권장 사항

**당장 사용하고 싶다면:**
- ✅ MCP 서버 (이미 작동 중)
- ✅ Projects 방법

**스킬로 만들고 싶다면:**
- skill-creator 사용 시도
- 또는 Claude Desktop 업데이트 대기

---

## 📝 현재 상황 요약

| 방법 | 상태 | 사용 가능 |
|------|------|-----------|
| MCP 서버 | ✅ 설정 완료 | **즉시 사용** |
| Projects | ⚙️ 설정 필요 | **3분 설정** |
| 스킬 (직접) | ❓ 버전 이슈 | 작동 안 함 |
| skill-creator | 🔄 시도 가능 | 시도해볼 가치 |

**결론:** MCP 서버나 Projects 방법을 사용하세요! 둘 다 완벽하게 작동합니다. 🎨✨
