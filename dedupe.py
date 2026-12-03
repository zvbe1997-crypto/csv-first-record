"""按列名去重，保留输入顺序和每个完整键第一次出现的记录。"""

import argparse
import csv
import os
import sys
import tempfile
from pathlib import Path


def deduplicate(source, destination, columns):
    if source.resolve() == destination.resolve() or (
        destination.exists() and source.samefile(destination)
    ):
        raise ValueError("输入与输出必须是两个不同的文件")

    removed = 0
    kept = 0
    seen = set()
    temp_path = None
    try:
        with source.open(encoding="utf-8-sig", newline="") as src:
            reader = csv.reader(src, strict=True)
            header = next(reader, [])
            if not header:
                raise ValueError("文件缺少表头")
            for name in columns:
                if header.count(name) != 1:
                    raise ValueError(f"表头中必须恰有一列名为「{name}」")
            positions = [header.index(name) for name in columns]
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8-sig", newline="",
                dir=destination.parent, delete=False,
            ) as output:
                temp_path = Path(output.name)
                writer = csv.writer(output)
                writer.writerow(header)
                for row in reader:
                    if len(row) != len(header):
                        raise ValueError(f"截至第 {reader.line_num} 行的记录与表头列数不一致")
                    key = tuple(row[i] for i in positions)
                    if all(value.strip() for value in key):
                        if key in seen:
                            removed += 1
                            continue
                        seen.add(key)
                    writer.writerow(row)
                    kept += 1
        os.replace(temp_path, destination)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)
    return kept, removed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="输入 CSV")
    parser.add_argument("output", type=Path, help="输出 CSV")
    parser.add_argument("--key", nargs="+", required=True, metavar="列名", help="一个或多个键列")
    args = parser.parse_args()
    try:
        kept, removed = deduplicate(args.input, args.output, args.key)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"处理失败：{exc}", file=sys.stderr)
        return 1
    print(f"保留 {kept} 条，去除 {removed} 条重复记录。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
