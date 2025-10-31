"""5개 페르소나의 템플릿 기반 프롬프트 생성기"""


class PhotographerAgent:
    """📸 사진작가 - 조명, 구도, 카메라 앵글"""

    @staticmethod
    def generate(topic: str) -> str:
        return f"""Professional photograph of {topic}, golden hour lighting, cinematic composition,
shot with DSLR camera, rule of thirds, shallow depth of field, dramatic natural lighting,
high detail, photorealistic, aspect ratio 16:9"""


class DigitalArtistAgent:
    """🎨 디지털 아티스트 - 색감, 스타일, 분위기"""

    @staticmethod
    def generate(topic: str) -> str:
        return f"""Digital art of {topic}, vibrant color palette, artistic style,
dreamy atmosphere, soft brush strokes, impressionistic, beautiful color gradients,
ethereal mood, creative composition, aspect ratio 16:9"""


class UIUXDesignerAgent:
    """💻 UI/UX 디자이너 - 레이아웃, 가독성, 사용성"""

    @staticmethod
    def generate(topic: str) -> str:
        return f"""Clean and modern design of {topic}, minimal layout, strong visual hierarchy,
balanced composition, professional aesthetics, negative space, organized elements,
user-friendly visual design, contemporary style, aspect ratio 16:9"""


class IllustratorAgent:
    """✏️ 일러스트레이터 - 표현 기법, 디테일, 텍스처"""

    @staticmethod
    def generate(topic: str) -> str:
        return f"""Hand-drawn illustration of {topic}, detailed line work, artistic shading,
rich textures, intricate patterns, expressive style, watercolor and ink technique,
creative visual storytelling, beautiful details, aspect ratio 16:9"""


class FilmDirectorAgent:
    """🎬 영화 감독 - 스토리텔링, 감성, 장면 연출"""

    @staticmethod
    def generate(topic: str) -> str:
        return f"""Cinematic scene of {topic}, dramatic framing, emotional storytelling,
movie-like composition, teal and orange color grading, atmospheric lighting,
epic cinematography, compelling visual narrative, widescreen format, aspect ratio 16:9"""
