# 🎨 Claude Desktop 스킬 업로드 가이드

## ✅ 완료!

**Image Prompt Generator** 스킬이 Claude Desktop에 추가되었습니다!

```
~/.claude/skills/image-prompt-generator.md
```

## 🔄 Claude Desktop 재시작

스킬을 활성화하려면:

1. **Claude Desktop 완전히 종료**
   ```bash
   pkill -9 Claude
   ```

2. **Claude Desktop 다시 시작**
   - Applications 폴더에서 Claude 실행
   - 또는 Spotlight에서 "Claude" 검색

3. **스킬 확인**
   - Claude Desktop 설정 열기 (⌘+,)
   - 왼쪽 메뉴에서 **"기능"** 클릭
   - **"스킬"** 섹션 확인
   - `image-prompt-generator` 활성화 확인

## 🎯 사용 방법

Claude Desktop에서 새 대화를 시작하고:

### 예시 1: 간단한 요청
```
"석양이 지는 바다"에 대한 이미지 프롬프트를 만들어줘
```

### 예시 2: 구체적인 요청
```
미래 도시의 야경에 대한 이미지 생성 프롬프트를 5가지 관점에서 만들어줘
```

### 예시 3: 여러 주제
```
다음 주제들로 이미지 프롬프트를 생성해줘:
1. 봄날의 벚꽃 정원
2. 우주 정거장 내부
3. 고양이와 강아지가 노는 모습
```

## 📊 예상 결과

Claude가 자동으로 스킬을 사용하여 다음과 같이 응답합니다:

```
🎨 Image Generation Prompts - 5 Expert Perspectives
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 📸 PHOTOGRAPHER (Lighting, Composition, Camera)
Professional photograph of [주제], golden hour lighting...

2. 🎨 DIGITAL ARTIST (Colors, Style, Atmosphere)
Digital art of [주제], vibrant color palette...

3. 💻 UI/UX DESIGNER (Layout, Hierarchy, Balance)
Clean and modern design of [주제]...

4. ✏️ ILLUSTRATOR (Technique, Detail, Texture)
Hand-drawn illustration of [주제]...

5. 🎬 FILM DIRECTOR (Story, Emotion, Cinematography)
Cinematic scene of [주제]...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 Tip: Copy any prompt to your favorite AI image generator!
```

## 🆚 스킬 vs MCP 서버

현재 두 가지 방법 모두 설치되어 있습니다:

### 📄 스킬 방식 (방금 설치)
- ✅ **간단함**: 마크다운 파일만 추가
- ✅ **빠름**: Claude가 직접 처리
- ✅ **관리 용이**: 파일 삭제로 제거
- ⚠️ **제한**: Claude의 기본 능력에 의존

**위치:** `~/.claude/skills/image-prompt-generator.md`

### 🔧 MCP 서버 방식 (이전 설치)
- ✅ **강력함**: 외부 코드 실행 가능
- ✅ **확장성**: Python 코드로 복잡한 로직 가능
- ⚠️ **복잡**: 서버 설정 필요
- ⚠️ **관리**: Python 환경 유지 필요

**위치:** `/Users/sunchulkim/src/image-prompt-skill-simple/`

### 🎯 어떤 것을 사용할까?

**스킬 방식 (추천)** ✅
- 단순하고 빠르게 사용하고 싶을 때
- 템플릿 기반으로 충분할 때
- 관리가 쉬운 것을 선호할 때

**MCP 서버 방식**
- 복잡한 로직이 필요할 때
- 외부 API 호출이 필요할 때
- LLM 통합이 필요할 때

## 🔧 스킬 관리

### 스킬 편집
```bash
# 스킬 파일 열기
code ~/.claude/skills/image-prompt-generator.md
# 또는
open -a TextEdit ~/.claude/skills/image-prompt-generator.md
```

### 스킬 비활성화
Claude Desktop 설정 → 기능 → 스킬에서 토글 OFF

### 스킬 제거
```bash
rm ~/.claude/skills/image-prompt-generator.md
```

## 🆕 새 스킬 추가

다른 스킬을 추가하려면:

```bash
# 1. 새 스킬 파일 생성
touch ~/.claude/skills/my-new-skill.md

# 2. 편집
code ~/.claude/skills/my-new-skill.md

# 3. Claude Desktop 재시작
```

스킬 파일 형식은 `image-prompt-generator.md`를 참고하세요.

## 📋 문제 해결

### 스킬이 보이지 않아요
1. 파일 위치 확인: `~/.claude/skills/image-prompt-generator.md`
2. Claude Desktop 완전 재시작
3. 설정 → 기능 → 스킬에서 활성화 확인

### 스킬이 작동하지 않아요
1. Claude에게 명확하게 요청:
   ```
   image-prompt-generator 스킬을 사용해서 "주제"로 프롬프트 만들어줘
   ```
2. 스킬 파일 문법 확인
3. Claude Desktop 버전 확인 (최신 버전 권장)

### 두 가지 방법이 충돌하나요?
아니요! 스킬과 MCP 서버는 독립적으로 작동합니다.
- 스킬: Claude가 지침을 따름
- MCP 서버: Claude가 도구로 호출

## 💡 팁

- 스킬은 자연어로 작성되어 Claude가 이해하기 쉽습니다
- 템플릿을 스킬에 포함시켜 일관성 있는 결과를 얻으세요
- 예시를 많이 포함할수록 Claude가 더 잘 따라합니다

## 🎉 완료!

이제 Claude Desktop을 재시작하고 사용해보세요!

```
"우주 정거장 내부"에 대한 이미지 프롬프트를 만들어줘
```
