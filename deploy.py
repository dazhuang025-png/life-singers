#!/usr/bin/env python3
"""部署 site/ 到 Vercel 项目 life-singers（生产）。
逐文件 upload_file 拿 sha，再 create_deployment 引用 sha。
注意：CLI 参数有单参长度上限，单个文件 base64 后须 < ~120KB。"""
import base64, hashlib, json, subprocess, sys
from pathlib import Path

SITE = Path(__file__).parent / "site"
VERCEL = "/opt/hatch/bin/vercel"

def call(name, args):
    r = subprocess.run([VERCEL, "call-tool", "--name", name,
                        "--arguments-json", json.dumps(args)],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        print(r.stdout[-2000:], r.stderr[-2000:], file=sys.stderr)
        raise SystemExit(f"{name} failed rc={r.returncode}")
    d = json.loads(r.stdout)
    return json.loads(d["content"][0]["text"])["result"]

files = []
for f in sorted(SITE.rglob("*")):
    if not f.is_file() or f.name.endswith(".jpg.b64"):
        continue  # .jpg.b64 是仓库存图文本，不部署
    data = f.read_bytes()
    sha = hashlib.sha1(data).hexdigest()
    b64 = base64.b64encode(data).decode()
    assert len(b64) < 120_000, f"{f} too big for CLI arg: {len(b64)}"
    call("upload_file", {"contentLength": len(data), "xNowDigest": sha,
                         "xNowSize": len(data), "requestBody": b64})
    rel = str(f.relative_to(SITE))
    files.append({"file": rel, "sha": sha, "size": len(data)})
    print("uploaded", rel, len(data))

result = call("create_deployment", {
    "forceNew": "1",
    "requestBody": {
        "name": "life-singers",
        "project": "life-singers",
        "target": "production",
        "files": files,
        "projectSettings": {"framework": None, "buildCommand": None,
                            "installCommand": None, "outputDirectory": None},
    }})
print(json.dumps({k: result.get(k) for k in
                  ("id", "url", "readyState", "target", "alias")},
                 ensure_ascii=False, indent=1))
Path("/tmp/life-singers-deployment.json").write_text(
    json.dumps(result, ensure_ascii=False), encoding="utf-8")
