#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""确权校验器测试：结构校验 / 哈希复核 / 篡改现形 / 只读边界。"""

import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from verify_manifest import (check_structure, load_manifest, sha256_file,
                             verify_dir)


def _manifest(**cat_overrides):
    base = {"schema": "shiniushan-manifest/1.0", "locked": True,
            "categories": {
                "核心文档": {"expected": 3, "items": []},
                "关键帧视觉资产": {"expected": 10, "items": []},
                "短视频封面": {"expected": 3, "items": []},
                "招商PPT配图": {"expected": 3, "items": []},
                "商用海报延展": {"expected": 6, "items": []},
                "归档确权信息": {"expected": 1, "items": []}}}
    base["categories"].update(cat_overrides)
    return base


class TestVerifyManifest(unittest.TestCase):
    def test_t1_template_structure_ok(self):
        """随仓模板结构必须通过校验。"""
        tpl = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "assets_manifest.template.json")
        problems = check_structure(load_manifest(tpl))
        self.assertEqual(problems, [])

    def test_t2_bad_schema_flagged(self):
        m = _manifest()
        m["schema"] = "other/0.9"
        self.assertTrue(any("schema" in p for p in check_structure(m)))

    def test_t3_missing_categories_flagged(self):
        self.assertTrue(check_structure({"schema": "shiniushan-manifest/1.0"}))

    def test_t4_item_overflow_flagged(self):
        m = _manifest(**{"核心文档": {"expected": 3, "items": [
            {"path": "a"}, {"path": "b"}, {"path": "c"}, {"path": "d"}]}})
        self.assertTrue(any("超 expected" in p for p in check_structure(m)))

    def test_t5_bad_hash_format_flagged(self):
        m = _manifest(**{"核心文档": {"expected": 3, "items": [
            {"path": "a", "sha256": "xyz"}]}})
        self.assertTrue(any("格式非法" in p for p in check_structure(m)))

    def test_t6_verify_ok(self):
        with tempfile.TemporaryDirectory() as d:
            body = "石牛山踏勘作业手册".encode("utf-8")
            with open(os.path.join(d, "manual.txt"), "wb") as f:
                f.write(body)
            m = _manifest(**{"核心文档": {"expected": 3, "items": [
                {"path": "manual.txt",
                 "sha256": sha256_file(os.path.join(d, "manual.txt"))}]}})
            result = verify_dir(m, d)
            self.assertTrue(result["ok"])
            self.assertEqual(result["checked"], 1)

    def test_t7_tamper_detected(self):
        """篡改现形：文件被私改后复核必须不一致。"""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "manual.txt")
            with open(path, "wb") as f:
                f.write(b"original")
            good = sha256_file(path)
            with open(path, "wb") as f:
                f.write(b"tampered!")
            m = _manifest(**{"核心文档": {"expected": 3, "items": [
                {"path": "manual.txt", "sha256": good}]}})
            result = verify_dir(m, d)
            self.assertFalse(result["ok"])
            self.assertEqual(result["mismatches"][0]["reason"], "哈希不符")

    def test_t8_missing_file_flagged(self):
        m = _manifest(**{"核心文档": {"expected": 3, "items": [
            {"path": "不存在.txt", "sha256": "a" * 64}]}})
        with tempfile.TemporaryDirectory() as d:
            result = verify_dir(m, d)
            self.assertFalse(result["ok"])
            self.assertEqual(result["mismatches"][0]["reason"], "缺失")

    def test_t9_empty_hash_entries_skipped(self):
        """模板态（哈希未填）不参与复核，不误报。"""
        m = _manifest(**{"核心文档": {"expected": 3, "items": [
            {"path": "a"}]}})
        with tempfile.TemporaryDirectory() as d:
            result = verify_dir(m, d)
            self.assertTrue(result["ok"])
            self.assertEqual(result["checked"], 0)

    def test_t10_verifier_never_writes(self):
        """只读边界：校验过程不得改写清单或资产。"""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "a.txt")
            with open(path, "wb") as f:
                f.write(b"data")
            before = sha256_file(path)
            m = _manifest(**{"核心文档": {"expected": 3, "items": [
                {"path": "a.txt", "sha256": before}]}})
            verify_dir(m, d)
            self.assertEqual(sha256_file(path), before)


if __name__ == "__main__":
    unittest.main()
