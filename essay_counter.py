#!/usr/bin/env python3
"""Count characters in a Chinese essay the way school exams do.

Chinese school compositions are usually specified as a character count
including punctuation, excluding the title and whitespace. This tool
reports that count plus a breakdown, and checks it against a target.

Examples:
    python3 essay_counter.py --file essay.txt --target 650
    python3 essay_counter.py --text "那天，我回家晚了。" --target 650
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

PUNCTUATION = set("，。！？；：、·…—「」『』（）《》〈〉【】“”‘’.,!?;:()[]{}<>\"'")


@dataclass(frozen=True)
class EssayCount:
    total: int
    chinese: int
    punctuation: int
    paragraphs: int

    def difference(self, target: int) -> int:
        return self.total - target


def count_essay(text: str) -> EssayCount:
    compact = re.sub(r"\s+", "", text)
    chinese = len(re.findall(r"[一-鿿]", compact))
    punctuation = sum(1 for ch in compact if ch in PUNCTUATION)
    paragraphs = len([p for p in re.split(r"\n\s*\n|\n", text.strip()) if p.strip()])
    return EssayCount(total=len(compact), chinese=chinese,
                      punctuation=punctuation, paragraphs=paragraphs)


def format_report(count: EssayCount, target: int | None = None) -> str:
    lines = [
        f"正文含标点: {count.total} 字",
        f"其中汉字: {count.chinese} 字",
        f"标点符号: {count.punctuation} 个",
        f"段落: {count.paragraphs} 段",
    ]
    if target is not None:
        diff = count.difference(target)
        if diff > 0:
            lines.append(f"目标 {target} 字: 超出 {diff} 字")
        elif diff < 0:
            lines.append(f"目标 {target} 字: 还差 {-diff} 字")
        else:
            lines.append(f"目标 {target} 字: 正好")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Count Chinese essay characters including punctuation.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", help="UTF-8 text file to count")
    group.add_argument("--text", help="text to count directly")
    parser.add_argument("--target", type=int, default=None,
                        help="target character count, e.g. 650")
    args = parser.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file else args.text
    print(format_report(count_essay(text), target=args.target))


if __name__ == "__main__":
    main()
