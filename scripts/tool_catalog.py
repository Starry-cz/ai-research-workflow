"""查询和校验共用 tools.yml 的单行字段格式。"""

import re


TOOL_START = re.compile(r"^  - id:\s*([a-z0-9][a-z0-9-]*)\s*$")
TOOL_FIELD = re.compile(r"^    ([a-z][a-z0-9_]*):\s*(.+?)\s*$")


def parse_tools(text: str) -> list[dict[str, str]]:
    """按条目读取本仓库约定的 YAML 子集，保留列表字段原文。"""
    entries: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for line in text.splitlines():
        start_match = TOOL_START.match(line)
        if start_match:
            if current is not None:
                entries.append(current)
            current = {"id": start_match.group(1)}
            continue
        field_match = TOOL_FIELD.match(line)
        if current is not None and field_match:
            current[field_match.group(1)] = field_match.group(2)
    if current is not None:
        entries.append(current)
    return entries
