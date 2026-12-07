#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""部署后把更新过的 URL 推给 IndexNow（Bing / Yandex / Seznam 即时收录）。

用法: python3 submit_indexnow.py            # 提交 docs 站全部页面
      python3 submit_indexnow.py URL [URL...]

前提：站点根目录已放 <key>.txt（build_docs.py 会生成）。
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
KEY = "7f2c9d1e4b6a8f3c5d0e2b7a9c4f1d6e"
ENDPOINT = "https://api.indexnow.org/indexnow"


def default_urls():
    sitemap = (ROOT / "site" / "sitemap.xml").read_text(encoding="utf-8")
    return re.findall(r"<loc>([^<]+)</loc>", sitemap)


def main():
    urls = sys.argv[1:] or default_urls()
    host = urls[0].split("/")[2]
    payload = {
        "host": host,
        "key": KEY,
        "keyLocation": "https://%s/%s.txt" % (host, KEY),
        "urlList": urls,
    }
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow %s -> HTTP %s（%d 个 URL）" % (host, r.status, len(urls)))


if __name__ == "__main__":
    main()
