"""LangGraph 워크플로우 - LLM 없이 템플릿 기반"""

from typing import Dict
from langgraph.graph import StateGraph, END
from app.state import GraphState
from app.agents.templates import (
    PhotographerAgent,
    DigitalArtistAgent,
    UIUXDesignerAgent,
    IllustratorAgent,
    FilmDirectorAgent,
)


def photographer_node(state: GraphState) -> Dict:
    """📸 사진작가 노드"""
    topic = state["topic"]
    prompt = PhotographerAgent.generate(topic)
    return {"photographer_prompt": prompt}


def digital_artist_node(state: GraphState) -> Dict:
    """🎨 디지털 아티스트 노드"""
    topic = state["topic"]
    prompt = DigitalArtistAgent.generate(topic)
    return {"digital_artist_prompt": prompt}


def ui_ux_designer_node(state: GraphState) -> Dict:
    """💻 UI/UX 디자이너 노드"""
    topic = state["topic"]
    prompt = UIUXDesignerAgent.generate(topic)
    return {"ui_ux_designer_prompt": prompt}


def illustrator_node(state: GraphState) -> Dict:
    """✏️ 일러스트레이터 노드"""
    topic = state["topic"]
    prompt = IllustratorAgent.generate(topic)
    return {"illustrator_prompt": prompt}


def film_director_node(state: GraphState) -> Dict:
    """🎬 영화 감독 노드"""
    topic = state["topic"]
    prompt = FilmDirectorAgent.generate(topic)
    return {"film_director_prompt": prompt}


def format_output_node(state: GraphState) -> Dict:
    """최종 출력 포맷팅"""
    lines = [
        "=" * 80,
        "🎨 이미지 생성 프롬프트 - 5가지 관점",
        "=" * 80,
        "",
        "1. 📸 사진작가 (조명, 구도, 카메라 앵글)",
        "-" * 80,
        state.get("photographer_prompt", ""),
        "",
        "2. 🎨 디지털 아티스트 (색감, 스타일, 분위기)",
        "-" * 80,
        state.get("digital_artist_prompt", ""),
        "",
        "3. 💻 UI/UX 디자이너 (레이아웃, 가독성, 사용성)",
        "-" * 80,
        state.get("ui_ux_designer_prompt", ""),
        "",
        "4. ✏️ 일러스트레이터 (표현 기법, 디테일, 텍스처)",
        "-" * 80,
        state.get("illustrator_prompt", ""),
        "",
        "5. 🎬 영화 감독 (스토리텔링, 감성, 장면 연출)",
        "-" * 80,
        state.get("film_director_prompt", ""),
        "",
        "=" * 80,
    ]
    return {"final_output": "\n".join(lines)}


def create_workflow() -> StateGraph:
    """LangGraph 워크플로우 생성"""
    workflow = StateGraph(GraphState)

    # 노드 추가
    workflow.add_node("photographer", photographer_node)
    workflow.add_node("digital_artist", digital_artist_node)
    workflow.add_node("ui_ux_designer", ui_ux_designer_node)
    workflow.add_node("illustrator", illustrator_node)
    workflow.add_node("film_director", film_director_node)
    workflow.add_node("format_output", format_output_node)

    # 엣지 추가 (순차 실행)
    workflow.set_entry_point("photographer")
    workflow.add_edge("photographer", "digital_artist")
    workflow.add_edge("digital_artist", "ui_ux_designer")
    workflow.add_edge("ui_ux_designer", "illustrator")
    workflow.add_edge("illustrator", "film_director")
    workflow.add_edge("film_director", "format_output")
    workflow.add_edge("format_output", END)

    return workflow.compile()


def visualize_workflow() -> str:
    """워크플로우를 Mermaid 다이어그램으로 시각화"""
    diagram = """
```mermaid
graph TD
    START([시작: 주제 입력]) --> PHOTO[📸 사진작가<br/>조명, 구도, 카메라]
    PHOTO --> ARTIST[🎨 디지털 아티스트<br/>색감, 스타일, 분위기]
    ARTIST --> UIUX[💻 UI/UX 디자이너<br/>레이아웃, 가독성]
    UIUX --> ILLUST[✏️ 일러스트레이터<br/>표현 기법, 디테일]
    ILLUST --> FILM[🎬 영화 감독<br/>스토리텔링, 감성]
    FILM --> FORMAT[📝 출력 포맷팅<br/>5개 프롬프트 통합]
    FORMAT --> END([종료: 결과 출력])

    style START fill:#e1f5ff
    style PHOTO fill:#fff4e6
    style ARTIST fill:#f3e5f5
    style UIUX fill:#e8f5e9
    style ILLUST fill:#fff3e0
    style FILM fill:#fce4ec
    style FORMAT fill:#e0f2f1
    style END fill:#e1f5ff
```
"""
    return diagram
