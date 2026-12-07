#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 URL 推给百度普通收录 API（站点验证后的主动推送，缩短发现时间）。

配额：无 ICP 备案的站点通常每个站点每天 10 条（以站长平台页面显示为准），
API 提交与手动提交共享配额；sitemap 提交是另一份配额且无备案站点常为 0。
token 不放仓库：从环境变量 BAIDU_TOKEN 或 ~/.baidu_token 读取。

用法:
  BAIDU_TOKEN=xxx python3 submit_baidu.py https://docs.linianai.com/            # 读 site/sitemap.xml 全部 URL
  BAIDU_TOKEN=xxx python3 submit_baidu.py https://docs.linianai.com/ URL2 ...   # 只推指定 URL
  （第一个参数是站点，必须与站长平台验证过的站点完全一致，含协议）
返回 JSON：success=成功条数，remain=当天剩余额度，not_same_site/not_valid 为被拒 URL。
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
ENDPOINT = "http://data.zz.baidu.com/urls"


def token():
    t = os.environ.get("BAIDU_TOKEN")
    if not t:
        p = Path.home() / ".baidu_token"
        if p.exists():
            t = p.read_text(encoding="utf-8").strip()
    if not t:
        sys.exit("缺少 BAIDU_TOKEN（环境变量或 ~/.baidu_token）")
    return t


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    site = sys.argv[1].rstrip("/")
    urls = sys.argv[2:]
    if not urls:
        sitemap = ROOT / "site" / "sitemap.xml"
        urls = re.findall(r"<loc>([^<]+)</loc>", sitemap.read_text(encoding="utf-8"))
    if not urls:
        sys.exit("没有可推送的 URL")
    body = ("\n".join(urls) + "\n").encode()
    req = urllib.request.Request(
        "%s?site=%s&token=%s" % (ENDPOINT, site, token()),
        data=body,
        headers={"Content-Type": "text/plain"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        resp = json.loads(r.read() or b"{}")
    print("百度推送 %s：success=%s remain=%s" % (site, resp.get("success"), resp.get("remain")))
    for k in ("not_same_site", "not_valid"):
        if resp.get(k):
            print("  %s: %s" % (k, "、".join(resp[k])))


if __name__ == "__main__":
    main()
