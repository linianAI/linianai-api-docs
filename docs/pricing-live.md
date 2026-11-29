# LinianAPI 价格表（实时抓取）

> 抓取时间：2026-11-29T11:50:47+08:00
> 数据来源：`GET https://api.linianai.com/api/pricing`（pricing_version `5a90f2b86c08bd983a9a...`）

## 计费公式

按量模型：**人民币价 = 模型系数(model_ratio) × 分组系数(group_ratio) × 14.6**，单位 元 / 100 万 tokens（输入）。输出价格 = 输入价 × completion_ratio（该字段缺失时输入输出同价）。

按次模型（图片/视频）：固定单价，见下表 `model_price` 列，单位 元/次。

## 分组与系数

| 分组 key | 中文名称 | 分组系数 group_ratio |
|---|---|---|
| `grok-feiyu` | Grok·飞宇线 | 0.381 |
| `default` | 经济档 | 1 |
| `vip` | VIP | 1 |
| `gpt-pro-nd` | GPT稳定·Pro不降智 | 1.1429 |
| `guomod-stable` | 国模稳定组 | 1.7778 |
| `gpt-pro` | GPT稳定·Pro | 3 |
| `claude-member` | Claude稳定·正价会员 | 3.3333 |
| `gpt-ultrafast` | GPT稳定·极速 | 3.5714 |
| `gpt-qiye` | GPT纯血·企业组 | 3.7143 |
| `guomod-key` | 国模官方Key | 4 |
| `gpt-fuge` | GPT纯血·官方Key | 5.1429 |
| `claude-maozi` | Claude纯血·Max毛子 | 6.6667 |
| `claude-vertex` | Claude纯血·Vertex官方 | 10 |
| `claude-max` | Claude纯血·Max真签 | 11.1111 |
| `claude-awsb` | Claude纯血·AWS | 27.7778 |

## 按量模型价格（默认分组：经济档）

| 模型 | 输入价（元/1M tokens） | 输出价（元/1M tokens） | 可用分组 |
|---|---|---|---|
| claude-fable-5 | 6.60 | 33.00 | Claude纯血·AWS、Claude稳定·正价会员、经济档、Claude纯血·Max毛子、Claude纯血·Vertex官方、Claude纯血·Max真签 |
| claude-fable-5-1 | 6.60 | 33.00 | Claude稳定·正价会员、经济档、Claude纯血·Max毛子、Claude纯血·Vertex官方、Claude纯血·Max真签、Claude纯血·AWS |
| claude-haiku-5-5 | 0.80 | 4.01 | Claude稳定·正价会员、经济档、Claude纯血·Max毛子、Claude纯血·Vertex官方、Claude纯血·Max真签、Claude纯血·AWS |
| claude-opus-4-7 | 3.30 | 16.50 | 经济档、Claude纯血·Vertex官方、Claude纯血·Max真签、Claude纯血·AWS、Claude稳定·正价会员 |
| claude-opus-4-8 | 3.30 | 16.50 | Claude稳定·正价会员、经济档、Claude纯血·Vertex官方、Claude纯血·Max真签、Claude纯血·AWS |
| claude-opus-5 | 3.30 | 16.50 | Claude纯血·AWS、Claude稳定·正价会员、经济档、Claude纯血·Max毛子、Claude纯血·Vertex官方、Claude纯血·Max真签 |
| claude-opus-5-5 | 2.64 | 13.20 | Claude纯血·AWS、Claude稳定·正价会员、经济档、Claude纯血·Max毛子、Claude纯血·Vertex官方、Claude纯血·Max真签 |
| claude-sonnet-4-6 | 0.59 | 2.97 | 经济档、Claude稳定·正价会员、Claude纯血·Vertex官方、Claude纯血·Max真签、Claude纯血·AWS |
| claude-sonnet-5 | 1.32 | 6.60 | Claude纯血·AWS、Claude稳定·正价会员、经济档、Claude纯血·Max毛子、Claude纯血·Vertex官方、Claude纯血·Max真签 |
| claude-sonnet-5-5 | 1.32 | 6.60 | Claude纯血·Max毛子、Claude纯血·Vertex官方、Claude纯血·Max真签、Claude纯血·AWS、Claude稳定·正价会员、经济档 |
| codex-auto-review | 0.39 | 4.63 | GPT稳定·极速、GPT纯血·企业组、GPT纯血·官方Key、经济档、GPT稳定·Pro不降智、GPT稳定·Pro |
| deepseek-flash | 3.65 | 14.60 | 经济档、国模官方Key |
| deepseek-v4-flash | 1.92 | 7.68 | 经济档 |
| deepseek-v4-flash-vision-exp | 1.92 | 7.68 | 经济档 |
| deepseek-v4-pro | 0.38 | 1.14 | 经济档、国模稳定组、国模官方Key |
| deepseek-v4.1-flash | 0.40 | 1.58 | 经济档、国模稳定组、国模官方Key |
| gemini-3-flash-preview | 2.20 | 13.20 | 经济档 |
| gemini-3.1-pro-preview | 3.08 | 18.48 | 经济档 |
| gemini-3.6-flash | 8.49 | 42.44 | 经济档 |
| gemini-3.8-flash | 8.49 | 42.44 | 经济档 |
| gemini-4-argon | 49.81 | 249.07 | 经济档 |
| gemini-4-carbon | 49.81 | 249.07 | 经济档 |
| gemini-4-hydrogen | 49.81 | 249.07 | 经济档 |
| gemini-4-neon | 49.81 | 249.07 | 经济档 |
| glm-5.2 | 7.68 | 26.88 | 经济档 |
| glm-5.3 | 8.54 | 29.88 | 国模官方Key、经济档、国模稳定组 |
| glm-5.3-flash | 0.88 | 3.09 | 经济档、国模稳定组、国模官方Key |
| gpt-5.6-luna | 0.31 | 1.85 | 经济档 |
| gpt-5.6-sol | 0.77 | 4.62 | 经济档、GPT稳定·Pro不降智、GPT稳定·Pro、GPT稳定·极速、GPT纯血·企业组、GPT纯血·官方Key |
| gpt-5.6-terra | 0.32 | 1.92 | GPT纯血·官方Key、经济档、GPT稳定·Pro不降智、GPT稳定·Pro、GPT稳定·极速、GPT纯血·企业组 |
| gpt-6-astra | 1.54 | 7.70 | 经济档、GPT稳定·Pro不降智、GPT稳定·Pro、GPT稳定·极速、GPT纯血·企业组、GPT纯血·官方Key |
| gpt-6-sol | 0.31 | 1.54 | 经济档、GPT稳定·Pro不降智、GPT稳定·Pro、GPT稳定·极速、GPT纯血·企业组、GPT纯血·官方Key |
| gpt-6.1-sol | 0.31 | 1.54 | GPT稳定·Pro不降智、GPT稳定·Pro、GPT稳定·极速、GPT纯血·企业组、GPT纯血·官方Key、经济档 |
| gpt-6.1-terra | 0.55 | 2.77 | GPT稳定·Pro、GPT稳定·极速、GPT纯血·企业组、GPT纯血·官方Key、经济档、GPT稳定·Pro不降智 |
| gpt-6.2-astra | 3.65 | 18.25 | 经济档、GPT稳定·Pro不降智、GPT稳定·Pro、GPT稳定·极速、GPT纯血·企业组、GPT纯血·官方Key |
| gpt-6.2-sol | 3.65 | 18.25 | GPT纯血·企业组、GPT纯血·官方Key、经济档、GPT稳定·Pro不降智、GPT稳定·Pro、GPT稳定·极速 |
| grok-4.5 | 4.82 | 14.45 | 经济档、Grok·飞宇线 |
| grok-4.6 | 4.82 | 14.45 | Grok·飞宇线、经济档 |
| grok-4.7 | 4.82 | 14.45 | 经济档、Grok·飞宇线 |
| kimi-k3 | 67.16 | 335.80 | 经济档、国模稳定组、国模官方Key |
| kimi-k3.1-pro | 9.49 | 49.64 | 经济档、国模稳定组、国模官方Key |
| mimo-v2.6-pro | 2.18 | 4.35 | 经济档、国模稳定组 |
| minimax-m3 | 1.08 | 4.34 | 经济档 |

## 按次计费模型

| 模型 | 单价（元/次） | 可用分组 |
|---|---|---|
| gpt-image-2 | 0.0242 | 经济档 |
| gpt-image-2.5-sunburst | 0.0242 | 经济档 |
| MiniMaxH3-480p-按次 | 1.7648 | 经济档 |
| wan2.2animate-v4-动作迁移 | 0.1600 | 经济档 |
| gpt-image-2.5-flare | 0.0242 | 经济档 |
| seedance-2.0-mini-900-720p | 1.8824 | 经济档 |
| MiniMaxH3-720p-按次 | 2.5882 | 经济档 |
| MiniMaxH3-2k | 2.2352 | 经济档 |
| seedance-2.0-720p | 1.7000 | 经济档 |
| seedream-5-lite | 0.1610 | 经济档 |
| MiniMaxH3-2k-按次 | 2.5300 | 经济档 |
| MiniMaxH3-480p | 1.7648 | 经济档 |
| grok-imagine-video-1.5 | 0.6000 | 经济档 |
| MiniMaxH3-720p | 2.5882 | 经济档 |
| seedance-2.0-480p | 0.9000 | 经济档 |
| gpt-image-2.6-flare | 0.0242 | 经济档 |
| gpt-image-2.6-sunburst | 0.0242 | 经济档 |
| sd2-903-720p | 8.5882 | 经济档 |
| seedance-2.0-fast-900-720p | 2.1176 | 经济档 |
| seedream-5-pro | 0.1840 | 经济档 |
