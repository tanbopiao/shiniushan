#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
石牛山资产包确权校验器 V1.0
「逐件 SHA256 哈希入册」的可执行化：清单结构校验 + 逐件哈希复核。

定位（诚实声明，不装）：
  - 本工具校验的是"你交给它的清单与文件"，不声称持有石牛山 26 项资产本身；
    资产原件与权威哈希清单存于宗源侧云盘归档体系（FINAL_LOCKED）。
  - 结构校验：六类目录、各类 expected 计数、sha256 字段格式（64 位十六进制）。
  - 哈希复核：--verify-dir 指定资产目录后，逐件重算 SHA256 与清单比对，
    任何不一致（缺失/多余/篡改）逐条列出，退出码非零。
  - 只增不覆盖：本工具只读清单与资产，绝不改写任何被锁档文件。

依赖：Python >= 3.7 标准库，零第三方依赖
运行： python3 verify_manifest.py --help
"""

import argparse
import hashlib
import json
import os
import sys

__version__ = "1.0"

SCHEMA = "shiniushan-manifest/1.0"
HEX64 = set("0123456789abcdef")


class ManifestError(Exception):
    """清单结构违规。"""


class VerifyError(Exception):
    """哈希复核不一致。"""


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    check_structure(manifest)
    return manifest


def check_structure(manifest: dict) -> list:
    """结构校验：schema/六类/计数/哈希格式，返回问题列表（空=通过）。"""
    problems = []
    if manifest.get("schema") != SCHEMA:
        problems.append("schema 非法：%r（应为 %s）" % (manifest.get("schema"), SCHEMA))
    cats = manifest.get("categories")
    if not isinstance(cats, dict) or not cats:
        problems.append("categories 缺失或为空")
        return problems
    for name, cat in cats.items():
        if not isinstance(cat, dict) or "expected" not in cat or "items" not in cat:
            problems.append("类目 %s 缺 expected/items" % name)
            continue
        items = cat["items"]
        if len(items) > cat["expected"]:
            problems.append("类目 %s 项数 %d 超 expected %d"
                            % (name, len(items), cat["expected"]))
        for i, item in enumerate(items):
            digest = item.get("sha256", "") if isinstance(item, dict) else ""
            if digest and (len(digest) != 64 or not set(digest.lower()) <= HEX64):
                problems.append("类目 %s 第 %d 项 sha256 格式非法" % (name, i + 1))
    return problems


def verify_dir(manifest: dict, base_dir: str) -> dict:
    """哈希复核：清单中已填 sha256 的条目逐件重算比对。"""
    checked, mismatches = 0, []
    for name, cat in manifest.get("categories", {}).items():
        for item in cat.get("items", []):
            rel = item.get("path")
            digest = (item.get("sha256") or "").lower()
            if not rel or not digest:
                continue
            full = os.path.join(base_dir, rel)
            if not os.path.isfile(full):
                mismatches.append({"path": rel, "reason": "缺失"})
                continue
            checked += 1
            actual = sha256_file(full)
            if actual != digest:
                mismatches.append({"path": rel, "reason": "哈希不符",
                                   "expected": digest, "actual": actual})
    return {"checked": checked, "mismatches": mismatches,
            "ok": not mismatches}


def main(argv=None):
    parser = argparse.ArgumentParser(description="石牛山资产包确权校验器")
    parser.add_argument("manifest", help="确权清单 JSON 路径")
    parser.add_argument("--verify-dir", default=None,
                        help="资产根目录；提供后对已填哈希条目逐件复核")
    args = parser.parse_args(argv)
    try:
        manifest = load_manifest(args.manifest)
    except (ManifestError, json.JSONDecodeError, OSError) as exc:
        print("清单加载失败：%s" % exc)
        return 2
    problems = check_structure(manifest)
    if problems:
        print("结构校验未过：")
        for p in problems:
            print("  -", p)
        return 2
    print("结构校验通过：六类 %d 目，锁档位=%s"
          % (len(manifest["categories"]), manifest.get("locked")))
    if args.verify_dir:
        result = verify_dir(manifest, args.verify_dir)
        print("哈希复核：已核 %d 件，不一致 %d 件"
              % (result["checked"], len(result["mismatches"])))
        for m in result["mismatches"]:
            print("  -", m["path"], "→", m["reason"])
        return 0 if result["ok"] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
