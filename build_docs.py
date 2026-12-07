#!/usr/bin/env python3
"""把 linianai-api-docs 的 Markdown 预渲染成纯静态 HTML 站点（SEO/GEO 友好）。

用法: python3 build_docs.py   # 输出到 ./site/
"""
import html
import json
import re
import subprocess
import time
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
OUT = ROOT / "site"
BASE = "https://docs.linianai.com"
SITE_NAME = "狸念API 文档"
# IndexNow key（Bing/Yandex/Seznam 即时收录）；文件 <key>.txt 放在站点根目录
INDEXNOW_KEY = "7f2c9d1e4b6a8f3c5d0e2b7a9c4f1d6e"
DESC = ("狸念API（LinianAPI）是国内直连的 AI API 中转服务：一个地址 "
        "https://api.linianai.com/v1 兼容 OpenAI 接口格式，聚合 Claude、GPT、"
        "DeepSeek、GLM、Kimi、Grok、Gemini 等主流模型，按量计费、失败不扣费，"
        "注册即送体验额度。")

# 页面定义: (源md, 输出名, 标题, 描述)
PAGES = [
    ("README.md", "index.html", "狸念API · AI API 中转服务文档（OpenAI 兼容 / 国内直连）",
     "狸念API 快速开始：注册、充值、创建令牌、选择分组档位，把 Base URL 换成 "
     "https://api.linianai.com/v1 即可调用 Claude/GPT/DeepSeek/GLM/Kimi/Grok/Gemini。"),
    ("docs/pricing-live.md", "pricing.html", "狸念API 价格表 - 全模型实时价格（元/百万tokens）",
     "狸念API 全模型价格表：Claude、GPT、DeepSeek、GLM、Kimi、Grok、Gemini 及图片视频模型"
     "按量计费价格，分组档位系数与计费公式说明。"),
    ("docs/api-reference.md", "api.html", "API 接口说明 - OpenAI / Anthropic 兼容调用示例",
     "狸念API 接口文档：Base URL https://api.linianai.com/v1，鉴权方式、chat/completions、"
     "messages、embeddings、images、audio 接口，流式输出、错误码与重试建议。"),
    ("docs/billing.md", "billing.html", "计费方式与扣费核对 - 公式、日志字段、失败退款",
     "狸念API 计费说明：人民币单价公式（model_ratio × 2 × 7.3）、输出倍率、缓存与按次计费、"
     "quota 换算、日志逐笔对账方法、失败不扣费与差异排查。"),
    ("docs/how-to-choose.md", "choose.html", "AI API 中转站怎么选：价格、稳定性与避坑指南（2026）",
     "选 AI API 中转站看什么：单价是否公开可复算、计费口径、失败是否扣费、渠道稳定性、"
     "支付与售后。附 6 项评估清单和常见套路说明。"),
    ("docs/claude-code.md", "claude-code.html", "在 Claude Code 中使用狸念API - 配置指南",
     "Claude Code 接入狸念API 配置方法：ANTHROPIC_BASE_URL 设为 https://api.linianai.com "
     "或 Base URL 设为 https://api.linianai.com/v1。"),
    ("docs/cursor.md", "cursor.html", "在 Cursor 中使用狸念API - 配置指南",
     "Cursor 接入狸念API：Base URL 设为 https://api.linianai.com/v1，填入令牌与模型名即可。"),
    ("docs/cherry-studio.md", "cherry-studio.html", "在 Cherry Studio 中使用狸念API - 配置指南",
     "Cherry Studio 添加狸念API 服务商：OpenAI 兼容地址 https://api.linianai.com/v1。"),
    ("docs/usdt.md", "usdt.html", "USDT（TRC20）充值指南 - 海外用户充值方式",
     "狸念API USDT 充值：TRC20 网络转账步骤、收银台汇率、到账时间、txid 排查、"
     "跨网络转账风险与常见问题。"),
    ("FAQ.md", "faq.html", "狸念API 常见问题 FAQ - 计费/退款/扣费核对",
     "狸念API 常见问题：如何计费、失败是否扣费、如何核对扣费、余额退款、客服联系方式。"),
]

# md 内部链接 -> 静态页映射
LINK_MAP = {
    "docs/pricing-live.md": "pricing.html",
    "pricing-live.md": "pricing.html",
    "docs/how-to-choose.md": "choose.html",
    "how-to-choose.md": "choose.html",
    "docs/api-reference.md": "api.html",
    "api-reference.md": "api.html",
    "docs/billing.md": "billing.html",
    "billing.md": "billing.html",
    "docs/usdt.md": "usdt.html",
    "usdt.md": "usdt.html",
    "docs/claude-code.md": "claude-code.html",
    "docs/cursor.md": "cursor.html",
    "docs/cherry-studio.md": "cherry-studio.html",
    "README.md": "index.html",
    "FAQ.md": "faq.html",
}
NAV = [("首页", "index.html"), ("价格表", "pricing.html"), ("接口", "api.html"),
       ("计费", "billing.html"), ("选型", "choose.html"),
       ("Claude Code", "claude-code.html"), ("Cursor", "cursor.html"),
       ("Cherry Studio", "cherry-studio.html"), ("USDT", "usdt.html"),
       ("常见问题", "faq.html")]

TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="AI API,API中转,OpenAI兼容,Claude API,GPT API,DeepSeek API,狸念API,LinianAPI,国内直连,按量计费">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{site}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"WebSite","name":"{site}","url":"{base}/","description":"{desc}","inLanguage":"zh-CN"}}
</script>
{schema}
{extra}
<style>
:root{{--bg:#0a0c10;--bg2:#0d1016;--panel:#13161d;--line:rgba(216,184,120,.20);--gold:#d8b878;--fg:#e8e6e1;--mut:#9aa0aa;--link:#e0c68a}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.8 -apple-system,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif}}
header{{border-bottom:1px solid var(--line);background:var(--bg2)}}
.wrap{{max-width:880px;margin:0 auto;padding:0 20px}}
.hd{{display:flex;align-items:center;justify-content:space-between;padding:14px 0;flex-wrap:wrap;gap:8px}}
.brand{{color:var(--gold);font-weight:700;font-size:18px;text-decoration:none}}
nav a{{color:var(--mut);text-decoration:none;margin-left:16px;font-size:14px}}
nav a:hover,nav a.on{{color:var(--gold)}}
main{{padding:36px 0 64px}}
h1,h2,h3{{color:var(--fg);line-height:1.4}}
h1{{font-size:26px;border-bottom:1px solid var(--line);padding-bottom:12px}}
h2{{font-size:20px;margin-top:36px}}
a{{color:var(--link)}}
code{{background:var(--panel);border:1px solid var(--line);border-radius:4px;padding:1px 6px;font-size:14px;font-family:ui-monospace,Menlo,Consolas,monospace}}
pre{{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:14px;overflow-x:auto}}
pre code{{border:0;padding:0;background:none}}
table{{border-collapse:collapse;width:100%;margin:16px 0;font-size:14px}}
th,td{{border:1px solid var(--line);padding:8px 10px;text-align:left}}
th{{background:var(--panel);color:var(--gold);font-weight:600}}
tr:nth-child(even) td{{background:rgba(255,255,255,.02)}}
blockquote{{border-left:3px solid var(--gold);margin:16px 0;padding:4px 16px;color:var(--mut);background:var(--bg2)}}
.foot{{border-top:1px solid var(--line);color:var(--mut);font-size:13px;padding:20px 0;text-align:center}}
.cta{{display:inline-block;background:var(--gold);color:#0a0c10;font-weight:600;border-radius:8px;padding:8px 18px;text-decoration:none;margin:6px 0}}
</style>
</head>
<body>
<header><div class="wrap hd">
<a class="brand" href="index.html">狸念API 文档</a>
<nav>{nav}</nav>
</div></header>
<main><div class="wrap">
{body}
<p><a class="cta" href="https://api.linianai.com" target="_blank" rel="noopener">进入狸念API 控制台 →</a></p>
</div></main>
<footer><div class="foot">© 2026 狸念API · 接口地址 <code>https://api.linianai.com/v1</code> · 客服 QQ 3690275016<br><a href="https://xinquji.com" target="_blank" rel="noopener noreferrer"><img src="https://xinquji.com/badge" alt="Featured on 新趣集" style="width:200px;height:54px;" width="200" height="54" /></a><a href="https://doforai.tools" target="_blank"><img src="https://doforai.tools/badge/feature-badge-white.webp" alt="Featured on doforai.tools" width="172" height="54"></a></div></footer>
</body>
</html>"""


def remap_links(text: str) -> str:
    def sub(m: re.Match) -> str:
        target = m.group(1)
        target = LINK_MAP.get(target, target)
        return f"]({target})"
    return re.sub(r"\]\(([^)]+\.md)\)", sub, text)


def faq_schema() -> str:
    """从 FAQ.md 抽 Q&A，生成 FAQPage 结构化数据（AI 搜索直接摘录用）。"""
    text = (ROOT / "FAQ.md").read_text(encoding="utf-8")
    pairs = []
    for m in re.finditer(r"^##\s+(.+?)\s*\n\n(.+?)(?=\n##\s|\Z)", text, re.S | re.M):
        q = m.group(1).strip()
        a = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m.group(2)).strip()
        a = re.sub(r"`([^`]+)`", r"\1", a).replace("\n", " ")
        pairs.append((q, a))
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }
    return '<script type="application/ld+json">%s</script>' % json.dumps(
        schema, ensure_ascii=False, separators=(",", ":"))


def git_date(src: str, fallback: str) -> str:
    """页面 lastmod 用源文件最后一次提交日期；未提交/无 git 时退回今天。"""
    try:
        d = subprocess.check_output(
            ["git", "log", "-1", "--format=%cs", "--", src],
            cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        d = ""
    return d or fallback


def _ld(obj: dict) -> str:
    return '<script type="application/ld+json">%s</script>' % json.dumps(
        obj, ensure_ascii=False, separators=(",", ":"))


def site_schema() -> str:
    """Organization：让搜索/AI 引擎知道这些页面属于同一个品牌。"""
    return _ld({
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": SITE_NAME.replace(" 文档", ""),
        "alternateName": ["LinianAPI", "狸念API"],
        "url": "https://api.linianai.com/",
        "description": "国内直连的 AI API 中转服务，OpenAI 兼容接口，聚合 Claude、GPT、"
                       "DeepSeek、GLM、Kimi、Grok、Gemini 等模型，按量计费、失败不扣费。",
    })


def breadcrumb_schema(out_name: str, title: str) -> str:
    items = [
        {"@type": "ListItem", "position": 1, "name": "文档首页", "item": f"{BASE}/index.html"},
        {"@type": "ListItem", "position": 2, "name": title.split(" - ")[0],
         "item": f"{BASE}/{out_name}"},
    ]
    return _ld({"@context": "https://schema.org", "@type": "BreadcrumbList",
                "itemListElement": items})


HOWTO = {
    "claude-code.html": (
        "在 Claude Code 中接入狸念API",
        "把 Claude Code 的接口地址切到狸念API，使用 Claude 系列模型。",
        [("配置环境变量", "设置 ANTHROPIC_BASE_URL 为 https://api.linianai.com，"
                          "ANTHROPIC_AUTH_TOKEN 为控制台创建的令牌。"),
         ("选择模型", "在 Claude Code 中填入模型名，如 claude-sonnet-4-5，见价格表。"),
         ("验证调用", "发起一次对话，确认返回正常并在控制台日志看到扣费记录。")],
    ),
    "cursor.html": (
        "在 Cursor 中接入狸念API",
        "在 Cursor 的模型设置中添加狸念API 的 OpenAI 兼容地址。",
        [("打开模型设置", "进入 Cursor Settings → Models。"),
         ("添加 OpenAI 兼容服务", "Base URL 填 https://api.linianai.com/v1，"
                                  "API Key 填控制台创建的令牌。"),
         ("填入模型名", "按价格表选择模型并保存，然后在对话中切换使用。")],
    ),
    "cherry-studio.html": (
        "在 Cherry Studio 中接入狸念API",
        "在 Cherry Studio 添加 OpenAI 兼容服务商，使用狸念API 的模型。",
        [("添加服务商", "打开设置 → 模型服务，添加一个 OpenAI 兼容提供商。"),
         ("填写地址与密钥", "API 地址填 https://api.linianai.com/v1，密钥填令牌。"),
         ("添加模型", "按价格表填入模型名，保存后即可对话。")],
    ),
}


def howto_schema(out_name: str) -> str:
    item = HOWTO.get(out_name)
    if not item:
        return ""
    name, desc, steps = item
    return _ld({
        "@context": "https://schema.org", "@type": "HowTo",
        "name": name, "description": desc,
        "step": [{"@type": "HowToStep", "position": i + 1, "name": s[0], "text": s[1]}
                 for i, s in enumerate(steps)],
    })


def page_schema(out_name: str, title: str) -> str:
    parts = [site_schema(), breadcrumb_schema(out_name, title), howto_schema(out_name)]
    if out_name == "faq.html":
        parts.append(faq_schema())
    return "\n".join(p for p in parts if p)


def build() -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / "docs").mkdir(exist_ok=True)
    today = time.strftime("%Y-%m-%d")
    md = markdown.Markdown(extensions=["tables", "fenced_code", "nl2br"])
    nav_html = " ".join(
        f'<a href="{href}">{label}</a>' for label, href in NAV)
    for src, out_name, title, desc in PAGES:
        text = (ROOT / src).read_text(encoding="utf-8")
        body = md.convert(remap_links(text))
        md.reset()
        page = TEMPLATE.format(
            title=html.escape(title), desc=html.escape(desc, quote=True),
            site=SITE_NAME, url=f"{BASE}/{out_name}", base=BASE,
            nav=nav_html, body=body,
            schema=page_schema(out_name, title), extra="")
        (OUT / out_name).write_text(page, encoding="utf-8")
        print(f"  {src} -> {out_name}")

    # IndexNow key 文件（Bing/Yandex 即时收录验证）
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")

    # robots.txt：明确放行搜索引擎与 AI 爬虫（GEO）
    (OUT / "robots.txt").write_text(
        """User-agent: *
Allow: /

# AI 爬虫明确放行（GEO）
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: Bytespider
Allow: /

Sitemap: https://docs.linianai.com/sitemap.xml
""", encoding="utf-8")

    # sitemap.xml
    urls = "\n".join(
        f"  <url><loc>{BASE}/{out}</loc><lastmod>{git_date(src, today)}</lastmod>"
        f"<changefreq>weekly</changefreq><priority>{'1.0' if out=='index.html' else '0.8'}</priority></url>"
        for src, out, _, _ in PAGES)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8")

    # 模型数量从价格页表里数，避免 llms.txt 写死过期数字
    pricing_md = (ROOT / "docs" / "pricing-live.md").read_text(encoding="utf-8")
    model_count = len(re.findall(r"^\| [a-zA-Z0-9]", pricing_md, re.M)) - 0
    page_lines = "\n".join(
        "- [%s](%s/%s)：%s" % (title.split(" - ")[0], BASE, out, desc)
        for _, out, title, desc in PAGES)

    # llms.txt（GEO：给大模型的结构化站点摘要）
    (OUT / "llms.txt").write_text(
        f"""# 狸念API (LinianAPI)

> 国内直连的 AI API 中转服务：一个地址、一个令牌调用 Claude、GPT、DeepSeek、GLM、Kimi、Grok、Gemini 等 {model_count} 个模型，兼容 OpenAI 接口格式，按量计费、失败不扣费。

接口地址（Base URL）：https://api.linianai.com/v1
协议：OpenAI 兼容（/v1/chat/completions 等），另有 Anthropic 原生 /v1/messages
计费：人民币价 = 模型系数 × 2 × 7.3 元/百万 tokens（输入），输出价 = 输入价 × completion_ratio；图片/视频按张、按次或按时长计费
支付：支付宝、微信、USDT（TRC20）
注册：https://api.linianai.com （新用户注册送 ¥0.3 体验额度；被邀请人首充返 25% 给邀请人）
客服 QQ：3690275016
价格更新时间：{today}（实时价格表见 {BASE}/pricing.html）

## 页面

{page_lines}
- [全部文档全文]({BASE}/llms-full.txt)：站点所有页面的 Markdown 原文，便于一次性检索与引用
""", encoding="utf-8")

    # llms-full.txt（GEO：整站原文喂给 AI 检索，避免只抓到摘要）
    full = ["# 狸念API (LinianAPI) 文档全文\n\n",
            "> 接口地址 https://api.linianai.com/v1 · 实时价格 %s/pricing.html · 客服 QQ 3690275016\n" % BASE]
    for src, out_name, title, _ in PAGES:
        full.append("\n---\n\n# %s\n\n来源: %s/%s\n\n%s\n" % (
            title, BASE, out_name, (ROOT / src).read_text(encoding="utf-8")))
    (OUT / "llms-full.txt").write_text("\n".join(full), encoding="utf-8")
    print("  robots.txt / sitemap.xml / llms.txt / llms-full.txt / IndexNow key 已生成")


if __name__ == "__main__":
    build()
