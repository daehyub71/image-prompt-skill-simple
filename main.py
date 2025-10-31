#!/usr/bin/env python
"""CLI 진입점 - LLM 없이 템플릿 기반"""

import click
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from app.workflow.graph import create_workflow, visualize_workflow

console = Console()


@click.group()
def cli():
    """이미지 생성 프롬프트 제너레이터"""
    pass


@cli.command()
@click.option('--topic', '-t', required=True, help='이미지 주제')
def generate(topic: str):
    """이미지 프롬프트 생성"""
    console.print(Panel(f"🎨 주제: {topic}", border_style="magenta"))

    with console.status("[bold green]5명의 전문가가 프롬프트를 생성 중..."):
        workflow = create_workflow()
        result = workflow.invoke({"topic": topic})

    console.print(result["final_output"])
    console.print("\n✨ Tip: 각 프롬프트를 DALL-E, Midjourney, Stable Diffusion 등에 사용하세요!")


@cli.command()
def visualize():
    """워크플로우 다이어그램 표시"""
    console.print("\n[bold cyan]📊 LangGraph 워크플로우 다이어그램[/bold cyan]\n")
    diagram = visualize_workflow()
    md = Markdown(diagram)
    console.print(md)
    console.print("\n[dim]이 다이어그램을 README.md에 복사하거나 Mermaid 뷰어에서 볼 수 있습니다.[/dim]\n")


if __name__ == "__main__":
    cli()
