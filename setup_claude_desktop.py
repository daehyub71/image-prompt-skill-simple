#!/usr/bin/env python
"""Claude Desktop 자동 설정 스크립트"""

import json
import os
from pathlib import Path
import shutil

def main():
    """Claude Desktop 설정 자동화"""

    # 프로젝트 경로
    project_path = Path(__file__).parent.absolute()

    # Claude Desktop 설정 파일 경로
    config_path = Path.home() / "Library/Application Support/Claude/claude_desktop_config.json"

    print("=" * 80)
    print("🎨 Image Prompt Generator - Claude Desktop 설정")
    print("=" * 80)
    print()

    # 1. 백업 생성
    if config_path.exists():
        backup_path = config_path.with_suffix('.json.backup')
        shutil.copy2(config_path, backup_path)
        print(f"✅ 기존 설정 백업: {backup_path}")
    else:
        print("ℹ️  새로운 설정 파일 생성")

    # 2. 설정 읽기 또는 생성
    if config_path.exists():
        with open(config_path, 'r') as f:
            config = json.load(f)
    else:
        config = {}

    # 3. mcpServers 섹션 확인
    if "mcpServers" not in config:
        config["mcpServers"] = {}

    # 4. image-prompt-generator 추가
    server_config = {
        "command": str(project_path / "venv/bin/python"),
        "args": [str(project_path / "mcp_server/server.py")],
        "env": {}
    }

    config["mcpServers"]["image-prompt-generator"] = server_config

    # 5. 디렉토리 생성
    config_path.parent.mkdir(parents=True, exist_ok=True)

    # 6. 저장
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)

    print(f"✅ Claude Desktop 설정 완료!")
    print()
    print(f"📁 설정 파일: {config_path}")
    print(f"🐍 Python 경로: {server_config['command']}")
    print(f"📄 서버 스크립트: {server_config['args'][0]}")
    print()
    print("=" * 80)
    print("🔄 다음 단계:")
    print("=" * 80)
    print("1. Claude Desktop을 완전히 종료하세요")
    print("2. Claude Desktop을 다시 시작하세요")
    print("3. 새 대화에서 '이미지 프롬프트 생성해줘'라고 입력하세요")
    print()
    print("💡 사용 예시:")
    print('   "석양이 지는 바다"에 대한 이미지 프롬프트를 만들어줘')
    print('   "미래 도시의 야경"으로 프롬프트 생성해줘')
    print("=" * 80)


if __name__ == "__main__":
    main()
