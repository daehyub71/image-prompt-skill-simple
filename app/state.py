"""LangGraph State"""

from typing import TypedDict


class GraphState(TypedDict):
    """워크플로우 상태"""
    topic: str
    photographer_prompt: str
    digital_artist_prompt: str
    ui_ux_designer_prompt: str
    illustrator_prompt: str
    film_director_prompt: str
    final_output: str
