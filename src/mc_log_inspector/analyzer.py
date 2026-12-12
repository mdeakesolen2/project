"""Core log parsing and summary logic."""

from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import re

LEVEL_RE = re.compile(r"\b(INFO|WARN|ERROR|SEVERE|FATAL)\b", re.IGNORECASE)
PLUGIN_RE = re.compile(r"\[([A-Za-z0-9_.-]+)\]")
TIMESTAMP_RE = re.compile(r"^\[([^\]]+)\]")

@dataclass
class LogSummary:
    total_lines: int
    warnings: int
    errors: int
    info: int
    other: int
    plugins: Counter
    examples: list[str]

def analyze_text(text: str, example_limit: int = 5) -> LogSummary:
    """Analyze log text and return counts plus a few warning/error examples."""
    counts = Counter()
    plugins = Counter()
    examples = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        match = LEVEL_RE.search(line)
        level = match.group(1).upper() if match else "OTHER"

        if level in {"WARN"}:
            counts["warnings"] += 1
        elif level in {"ERROR", "SEVERE", "FATAL"}:
            counts["errors"] += 1
        elif level == "INFO":
            counts["info"] += 1
        else:
            counts["other"] += 1

        # Many Minecraft plugin log messages use a [PluginName] prefix.
        plugin_match = PLUGIN_RE.search(line)
        if plugin_match:
            plugins[plugin_match.group(1)] += 1

        if level in {"WARN", "ERROR", "SEVERE", "FATAL"} and len(examples) < example_limit:
            examples.append(line)

    return LogSummary(
        total_lines=sum(counts.values()),
        warnings=counts["warnings"],
        errors=counts["errors"],
        info=counts["info"],
        other=counts["other"],
        plugins=plugins,
        examples=examples,
    )

def analyze_file(path: str | Path, example_limit: int = 5) -> LogSummary:
    """Read a UTF-8 log file and analyze it."""
    log_path = Path(path)
    text = log_path.read_text(encoding="utf-8", errors="replace")
    return analyze_text(text, example_limit=example_limit)
