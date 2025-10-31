#!/usr/bin/env python
"""MCP Server for Claude Desktop - Image Prompt Generator"""

import asyncio
import logging
import sys
from pathlib import Path
from typing import Any

# 프로젝트 루트를 Python 경로에 추가
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
from mcp import types
from app.workflow.graph import create_workflow

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("image-prompt-mcp")

# MCP 서버 생성
server = Server("image-prompt-generator")


@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """사용 가능한 도구 목록"""
    return [
        types.Tool(
            name="generate-image-prompts",
            description=(
                "주제를 입력받아 5명의 전문가 페르소나(사진작가, 디지털 아티스트, "
                "UI/UX 디자이너, 일러스트레이터, 영화감독)가 작성한 "
                "이미지 생성 AI용 프롬프트를 반환합니다. "
                "모든 프롬프트는 16:9 비율입니다. "
                "LLM 없이 템플릿 기반으로 즉시 생성됩니다."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "topic": {
                        "type": "string",
                        "description": "이미지 주제 (예: '석양이 지는 바다', '미래 도시의 야경', '봄날의 벚꽃 정원')"
                    }
                },
                "required": ["topic"]
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(
    name: str,
    arguments: dict[str, Any] | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """도구 호출 처리"""

    if name != "generate-image-prompts":
        raise ValueError(f"Unknown tool: {name}")

    if not arguments or "topic" not in arguments:
        raise ValueError("Missing required argument: topic")

    topic = arguments["topic"]
    logger.info(f"Generating image prompts for topic: {topic}")

    try:
        # 워크플로우 실행 (비동기)
        workflow = create_workflow()
        result = await asyncio.to_thread(
            workflow.invoke,
            {"topic": topic}
        )

        # 결과 반환
        return [
            types.TextContent(
                type="text",
                text=result["final_output"]
            )
        ]

    except Exception as e:
        logger.error(f"Error generating prompts: {e}")
        return [
            types.TextContent(
                type="text",
                text=f"❌ Error: {str(e)}"
            )
        ]


async def main():
    """MCP 서버 실행"""
    async with stdio_server() as (read_stream, write_stream):
        logger.info("Image Prompt Generator MCP server starting...")
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="image-prompt-generator",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                )
            )
        )
        logger.info("Image Prompt Generator MCP server stopped")


if __name__ == "__main__":
    asyncio.run(main())
