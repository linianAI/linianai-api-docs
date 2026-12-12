#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从线上 /api/pricing 生成 docs/pricing-live.md（公开价格页的唯一数据源）。

用法: python3 gen_pricing.py

口径（与 new-api billingexpr 一致，见 pkg/billingexpr/expr.md）：
  · 表达式里的 token 系数就是 $/1M 的真实价格（p * 2.5 = $2.5/1M 输入）
  · fixed(0.01) = $0.01/次（按次计费）
  · 人民币 = 美元 × Price（默认 7.3）
  · 旧 ModelRatio 路径：¥/1M = model_ratio × 2 × Price（2 来自 500000 quota = $1）

为什么不再用 model_price：2026-12 起按次模型都切到 tiered_expr，
model_price 是切换前的遗留字段，和真实扣费对不上（如 kling-image-3.0
model_price=0.0413 但表达式 fixed(0.059361)，真实价是 ¥0.43/张）。
"""
import json
import re
import ssl
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs" / "pricing-live.md"
API = "https://api.linianai.com/api/pricing"
PRICE = 7.3  # 1 美元额度 = 7.3 元；与 options.Price 一致

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


def fetch():
    req = urllib.request.Request(API, headers={"User-Agent": "Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(req, timeout=30, context=CTX).read().decode())


def money(x):
    """最多 4 位小数，去掉无意义的 0。"""
    s = ("%.4f" % x).rstrip("0").rstrip(".")
    return s if s else "0"


def token_prices(item):
    """返回 (输入¥/1M, 输出¥/1M, 备注)；不适用时返回 None。"""
    expr = item.get("billing_expr") or ""
    mr = float(item.get("model_ratio") or 0)
    cr = float(item.get("completion_ratio") or 0)
    if expr and (" p " in expr or "p *" in expr or "p*" in expr) and "image_count" not in expr:
        # 表达式按 token 计费：系数就是 $/1M
        # 长上下文档：len < 32000 ? tier("in32000", ...) : tier("over32000", ...)
        # 不单独标出来，客户在价格页只看到短档价，超长请求被按长档扣费会觉得对不上账。
        lm = re.search(
            r'len\s*<\s*(\d+)\s*\?\s*tier\("[^"]*",(.*?)\)\s*:\s*tier\("[^"]*",(.*)\)\s*$', expr)
        if lm:
            def coef(body, var):
                mm = re.search(r'(?<![a-z])' + var + r'\s*\*\s*([\d.]+)', body)
                return float(mm.group(1)) * PRICE if mm else 0.0
            sp, sc = coef(lm.group(2), 'p'), coef(lm.group(2), 'c')
            lp, lc = coef(lm.group(3), 'p'), coef(lm.group(3), 'c')
            note = "长上下文 ≥%sK tokens：¥%s/¥%s" % (
                money(float(lm.group(1)) / 1000), money(lp), money(lc))
            return sp, sc, note
        tiers = re.findall(
            r'tier\("([^"]+)",\s*p\s*\*\s*([\d.]+)\s*\+\s*c\s*\*\s*([\d.]+)\s*\)', expr)
        if tiers:
            parts = ["%s ¥%s/¥%s" % (name, money(float(pi) * PRICE), money(float(pc) * PRICE))
                     for name, pi, pc in tiers]
            return None, None, "按 token 分时：" + " · ".join(parts)
        m = re.search(r'p\s*\*\s*([\d.]+)', expr)
        if m:
            pi = float(m.group(1)) * PRICE
            mc = re.search(r'c\s*\*\s*([\d.]+)', expr)
            po = float(mc.group(1)) * PRICE if mc else pi
            return pi, po, ""
    if mr <= 0:
        return None
    pi = mr * 2 * PRICE
    po = pi * cr if cr else pi
    return pi, po, ""


def percall_prices(item):
    """按次模型：返回 (价格文本, 说明)。解析不了就原样给出表达式。"""
    expr = item.get("billing_expr") or ""
    if not expr:
        mp = float(item.get("model_price") or 0)
        if mp > 0:
            return "¥%s/次" % money(mp * PRICE), ""
        return None

    # 每秒计费：u("seconds") * N
    sec = re.findall(r'u\("seconds"\)\s*\*\s*([\d.]+)', expr)
    if sec:
        parts = ["¥%s/秒" % money(float(v) * PRICE) for v in dict.fromkeys(sec)]
        return " · ".join(parts), "按时长计费（秒 × 单价）"

    fixed = re.findall(r'fixed\(([\d.]+)\)', expr)
    if not fixed:
        return "见计费表达式", "`%s`" % expr

    # 时长档：seconds==5 / ==10
    secs = re.findall(r'"seconds"\)\s*==\s*"?(\d+)"?', expr)
    if secs:
        # 表达式结构：resolution 三目 × seconds 三目，按出现顺序配对
        vals = [float(v) * PRICE for v in fixed]
        hi = [v for v in vals]
        pairs = []
        # 常见结构：l5, l10, h5, h10（低/高分辨率 × 5s/10s）
        if len(vals) == 4:
            pairs = [("480P/720P", "5s", vals[0]), ("480P/720P", "10s", vals[1]),
                     ("1080P", "5s", vals[2]), ("1080P", "10s", vals[3])]
        elif len(vals) == 2:
            pairs = [("", "5s", vals[0]), ("", "10s", vals[1])]
        if pairs:
            grouped = {}
            for res, dur, v in pairs:
                grouped.setdefault(res, []).append("%s ¥%s" % (dur, money(v)))
            txt = "；".join(("%s：%s" % (res, " · ".join(ds))) if res else " · ".join(ds)
                           for res, ds in grouped.items())
            return txt, "按时长/分辨率计费"

    # 分辨率档（图片）：param("resolution") == "2K" ? fixed(a) : ... fixed(c)
    res_hits = re.findall(r'param\("resolution"\)\s*==\s*"([^"]+)"[^?]*\?\s*[^:]*?fixed\(([\d.]+)\)', expr)
    if res_hits:
        parts = ["%s ¥%s/张" % (name, money(float(v) * PRICE)) for name, v in res_hits]
        # 末尾 default 分支
        tail = re.search(r':\s*tier\("[^"]*",\s*fixed\(([\d.]+)\)\)', expr)
        if tail:
            parts.append("标准 ¥%s/张" % money(float(tail.group(1)) * PRICE))
        return " · ".join(parts), "按分辨率/张计费"

    if "image_count" in expr:
        return "¥%s/张" % money(float(fixed[0]) * PRICE), "按张计费"

    return "¥%s/次" % money(float(fixed[0]) * PRICE), "按次计费"


def main():
    d = fetch()
    data = d.get("data") or []
    version = d.get("pricing_version") or ""
    groups = d.get("usable_group") or {}
    vendors = {v["id"]: v["name"] for v in (d.get("vendors") or [])}
    gorder = list(groups.keys())

    token_rows, percall_rows, notes = [], [], []
    for it in data:
        name = it["model_name"]
        expr = it.get("billing_expr") or ""
        # 只展示对用户可见的分组；enable_groups 里偶有内部路由分组（gpt-bjz 等）
        eg = [groups[g] for g in (it.get("enable_groups") or []) if g in groups]
        eg.sort(key=lambda g: gorder.index(next(k for k, v in groups.items() if v == g)))
        gtxt = "、".join(eg)
        percall = ("image_count" in expr or "seconds" in expr or "duration" in expr
                   or it.get("quota_type") == 1 or float(it.get("model_price") or 0) > 0)
        if percall:
            pc = percall_prices(it)
            if pc:
                percall_rows.append((vendors.get(it.get("vendor_id"), ""), name, pc[0], pc[1], gtxt))
            continue
        tp = token_prices(it)
        if tp and tp[0] is not None:
            token_rows.append((vendors.get(it.get("vendor_id"), ""), name,
                               money(tp[0]), money(tp[1]), tp[2], gtxt))
        elif tp and tp[2].startswith("按 token 分时"):
            notes.append((vendors.get(it.get("vendor_id"), ""), name, tp[2], gtxt))

    token_rows.sort(key=lambda r: (r[0], r[1]))
    notes.sort(key=lambda r: (r[0], r[1]))
    percall_rows.sort(key=lambda r: (r[0], r[1]))

    L = []
    L.append("# LinianAPI 价格表（实时抓取）\n")
    L.append("> 数据更新时间：%s（价格没有变化时不重写本文件）" % time.strftime("%Y-%m-%dT%H:%M:%S%z"))
    L.append("> 数据来源：`GET https://api.linianai.com/api/pricing`（pricing_version `%s`）\n"
             % version[:24])
    L.append("## 计费公式\n")
    L.append("按量模型：**人民币价 = 模型系数(model_ratio) × 2 × 7.3**，单位 元 / 100 万 tokens（输入）。"
             "输出价格 = 输入价 × completion_ratio（该字段缺失时输入输出同价）。\n")
    L.append("按次模型（图片/视频）：按张、按次或按时长计费，见下方「按次计费模型」表；"
             "表内金额由线上计费表达式按 1 美元 = 7.3 元换算。\n")
    L.append("## 分组说明\n")
    L.append("各分组当前为**同价**（group_ratio 全部为 1），分组代表可用渠道线路与稳定性档位，"
             "不影响单价。同一模型在下列任意分组下价格一致。\n")
    L.append("| 分组 key | 中文名称 |")
    L.append("|---|---|")
    for k in gorder:
        L.append("| `%s` | %s |" % (k, groups[k]))
    L.append("")
    L.append("## 按量模型价格（元 / 100 万 tokens）\n")
    L.append("| 模型 | 输入价 | 输出价 | 备注 | 可用分组 |")
    L.append("|---|---|---|---|---|")
    for _, name, pi, po, note, gtxt in token_rows:
        L.append("| %s | %s | %s | %s | %s |" % (name, pi, po, note, gtxt))
    if notes:
        L.append("")
        L.append("**分时计价模型**（工作日高峰/闲时不同价）：\n")
        L.append("| 模型 | 价格（元 / 100 万 tokens，输入/输出） | 可用分组 |")
        L.append("|---|---|---|")
        for _, name, txt, gtxt in notes:
            L.append("| %s | %s | %s |" % (name, txt.replace("按 token 分时：", ""), gtxt))
    L.append("")
    L.append("## 按次计费模型（图片 / 视频）\n")
    L.append("| 模型 | 价格 | 说明 | 可用分组 |")
    L.append("|---|---|---|---|")
    for _, name, price, note, gtxt in percall_rows:
        L.append("| %s | %s | %s | %s |" % (name, price, note, gtxt))
    L.append("")

    text = "\n".join(L)
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    strip_time = lambda t: re.sub(r"^> 数据更新时间：.*\n?", "", t, flags=re.M)
    if old and strip_time(old) == strip_time(text):
        print("价格与上次一致，%s 保持不变" % OUT)
        return
    OUT.write_text(text, encoding="utf-8")
    print("写出 %s：按量 %d 个、分时 %d 个、按次 %d 个（共 %d）"
          % (OUT, len(token_rows), len(notes), len(percall_rows), len(data)))


if __name__ == "__main__":
    main()
