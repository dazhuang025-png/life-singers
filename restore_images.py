#!/usr/bin/env python3
"""把仓库里的 .jpg.b64 还原成 .jpg（图片二进制经 base64 文本入仓）。
用法：在仓库根目录运行 python3 restore_images.py，site/ 下所有 .jpg.b64 会解码为同名 .jpg。"""
import base64, pathlib
root = pathlib.Path(__file__).parent / "site"
n = 0
for b64 in sorted(root.rglob("*.jpg.b64")):
    out = b64.with_suffix("")  # 去掉 .b64，保留 .jpg
    out.write_bytes(base64.b64decode(b64.read_text()))
    print(out.relative_to(root.parent), out.stat().st_size)
    n += 1
print(f"还原 {n} 张图片")
