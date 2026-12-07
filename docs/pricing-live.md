# LinianAPI 价格表（实时抓取）

> 数据更新时间：2026-12-08T00:42:55+0800（价格没有变化时不重写本文件）
> 数据来源：`GET https://api.linianai.com/api/pricing`（pricing_version `a42d372ccf0b5dd13ecf7120`）

## 计费公式

按量模型：**人民币价 = 模型系数(model_ratio) × 2 × 7.3**，单位 元 / 100 万 tokens（输入）。输出价格 = 输入价 × completion_ratio（该字段缺失时输入输出同价）。

按次模型（图片/视频）：按张、按次或按时长计费，见下方「按次计费模型」表；表内金额由线上计费表达式按 1 美元 = 7.3 元换算。

## 分组说明

各分组当前为**同价**（group_ratio 全部为 1），分组代表可用渠道线路与稳定性档位，不影响单价。同一模型在下列任意分组下价格一致。

| 分组 key | 中文名称 |
|---|---|
| `claude-awsb` | Claude纯血·AWS |
| `claude-maozi` | Claude纯血·Max毛子 |
| `claude-max` | Claude纯血·Max真签 |
| `claude-member` | Claude稳定·正价会员 |
| `claude-vertex` | Claude纯血·Vertex官方 |
| `default` | 经济档 |
| `gpt-fuge` | GPT纯血·官方Key |
| `gpt-pro` | GPT稳定·Pro |
| `gpt-pro-nd` | GPT稳定·Pro不降智 |
| `gpt-qiye` | GPT纯血·企业组 |
| `gpt-ultrafast` | GPT稳定·极速 |
| `grok-feiyu` | Grok·飞宇线 |
| `guomod-key` | 国模官方Key |
| `guomod-stable` | 国模稳定组 |
| `vip` | VIP会员档 |

## 按量模型价格（元 / 100 万 tokens）

| 模型 | 输入价 | 输出价 | 可用分组 |
|---|---|---|---|
| claude-fable-5-2 | 19.2 | 96 | 经济档 |
| claude-haiku-4-5-20251001 | 6.935 | 34.675 | 经济档 |
| claude-opus-4-6 | 34.675 | 173.375 | Claude稳定·正价会员、经济档 |
| claude-sonnet-4-5 | 20.805 | 104.025 | 经济档 |
| codex-auto-review | 19.6166 | 235.3987 | 经济档 |
| deepseek-v4.1-flash-1017 | 0.3869 | 1.5476 | 经济档、国模稳定组 |
| gemini-3.5-flash | 9 | 54.0001 | 经济档 |
| glm-4.5-air | 0.76 | 5.7 | 经济档 |
| glm-4.7 | 2.85 | 13.301 | 经济档 |
| glm-5 | 3.8 | 17.1 | 经济档 |
| glm-5-turbo | 4.75 | 20.9 | 经济档 |
| glm-5.1 | 5.7 | 22.8 | 经济档 |
| glm-5.3-flashx | 0.96 | 3.36 | 经济档、国模官方Key、国模稳定组 |
| glm-5.3-prime | 15.84 | 55.44 | 经济档、国模官方Key |
| glm-5.4 | 1.386 | 4.3562 | 经济档、国模官方Key |
| grok-4.7-build-fast | 1.92 | 5.76 | 经济档、Grok·飞宇线 |
| kimi-k2.6 | 6.175 | 25.651 | 经济档 |
| kimi-k2.7-code | 6.175 | 25.651 | 经济档 |
| kimi-k2.7-code-highspeed | 12.35 | 51.3019 | 经济档 |
| kimi-k3.1-pro-highspeed | 24.7 | 129.2057 | 经济档、国模官方Key |
| qwen3.7-plus | 1.9 | 7.6 | 经济档 |
| claude-fable-5 | 9.9 | 49.5001 | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude纯血·Vertex官方、经济档 |
| claude-fable-5-1 | 9.6 | 48.0001 | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude纯血·Vertex官方、经济档 |
| claude-haiku-5-5 | 0.7008 | 3.504 | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-opus-4-7 | 34.675 | 173.375 | Claude纯血·AWS、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-opus-4-8 | 34.675 | 173.375 | Claude纯血·AWS、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-opus-5 | 35.04 | 175.2 | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-opus-5-5 | 28.032 | 140.16 | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-sonnet-4-6 | 21.024 | 105.12 | Claude纯血·AWS、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-sonnet-5 | 1.92 | 9.6 | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-sonnet-5-5 | 14.016 | 70.08 | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| gemini-3.1-pro-preview | 12 | 72 | 经济档 |
| gemini-3.6-flash | 4.5 | 22.5001 | 经济档 |
| gemini-3.8-flash | 4.5 | 22.5001 | 经济档 |
| gemini-4-argon | 24 | 120 | 经济档 |
| gemini-4-carbon | 24 | 120 | 经济档 |
| gemini-4-hydrogen | 9 | 45 | 经济档 |
| gemini-4-neon | 18 | 90 | 经济档 |
| kimi-k3 | 9.6 | 48.0001 | 经济档、国模官方Key、国模稳定组 |
| kimi-k3.1-pro | 6.24 | 32.6415 | 经济档、国模官方Key、国模稳定组 |
| gpt-5.6-sol | 1.4994 | 8.9965 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-5.6-terra | 0.6001 | 3.6004 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6-astra | 13.14 | 65.7 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6-sol | 0.6001 | 3.0003 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.1-sol | 0.6001 | 3.0003 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.1-terra | 0.3504 | 1.752 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.2-astra | 10.512 | 52.56 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.2-sol | 0.6001 | 3.0003 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-image-2.6-flare | 547.5 | 1095 | 经济档 |
| gpt-image-2.6-sunburst | 547.5 | 1095 | 经济档 |
| deepseek-v4-pro | 0.3869 | 1.1607 | 经济档、国模官方Key、国模稳定组 |
| deepseek-v4.1-flash | 0.3869 | 1.5476 | 经济档、国模官方Key、国模稳定组 |
| glm-5.2 | 7.6 | 26.6 | 经济档 |
| glm-5.3 | 7.6 | 26.6 | 经济档、国模官方Key、国模稳定组 |
| glm-5.3-flash | 0.76 | 2.66 | 经济档、国模官方Key、国模稳定组 |
| grok-4.5 | 4.38 | 13.14 | 经济档 |
| grok-4.6 | 4.38 | 13.14 | 经济档 |
| grok-4.7 | 4.38 | 13.14 | 经济档 |

**分时计价模型**（工作日高峰/闲时不同价）：

| 模型 | 价格（元 / 100 万 tokens，输入/输出） | 可用分组 |
|---|---|---|
| deepseek-flash | 高峰 ¥1.8771/¥7.5085 · 闲时 ¥0.9386/¥3.7543 | 经济档、国模官方Key |

## 按次计费模型（图片 / 视频）

| 模型 | 价格 | 说明 | 可用分组 |
|---|---|---|---|
| MiniMax-H3-Max | 480P/720P：5s ¥4.95 · 10s ¥9.9；1080P：5s ¥7.5 · 10s ¥15 | 按时长/分辨率计费 | 经济档 |
| kling-2.5 | 480P/720P：5s ¥3.25 · 10s ¥6.4999；1080P：5s ¥5.4166 · 10s ¥10.8333 | 按时长/分辨率计费 | 经济档 |
| kling-3.0 | 480P/720P：5s ¥6.5 · 10s ¥13.0001；1080P：5s ¥13.0001 · 10s ¥26.0001 | 按时长/分辨率计费 | 经济档 |
| kling-3.0-omni | 480P/720P：5s ¥6.5 · 10s ¥13.0001；1080P：5s ¥10.8334 · 10s ¥21.6668 | 按时长/分辨率计费 | 经济档 |
| kling-3.0-turbo | 480P/720P：5s ¥8.6667 · 10s ¥17.3334；1080P：5s ¥10.8334 · 10s ¥21.6668 | 按时长/分辨率计费 | 经济档 |
| kling-image-3.0 | ¥0.4333/张 | 按张计费 | 经济档 |
| kling-image-3.0-omni | 4K ¥0.8667/张 · 标准 ¥0.4333/张 | 按分辨率/张计费 | 经济档 |
| kling-image-o1 | 4K ¥0.8667/张 · 标准 ¥0.4333/张 | 按分辨率/张计费 | 经济档 |
| kling-o1 | 480P/720P：5s ¥6.5 · 10s ¥13.0001；1080P：5s ¥8.6667 · 10s ¥17.3334 | 按时长/分辨率计费 | 经济档 |
| nano-banana | 2K ¥1.0767/张 · 4K ¥1.3033/张 · 标准 ¥0.85/张 | 按分辨率/张计费 | 经济档 |
| nano-banana-2 | 2K ¥2.125/张 · 4K ¥3.1733/张 · 标准 ¥1.4167/张 | 按分辨率/张计费 | 经济档 |
| nano-banana-2-lite | 2K ¥0.8557/张 · 4K ¥1.0285/张 · 标准 ¥0.714/张 | 按分辨率/张计费 | 经济档 |
| nano-banana-pro | 4K ¥5.1/张 · 标准 ¥2.8333/张 | 按分辨率/张计费 | 经济档 |
| qwen-image-3.0 | ¥0.378/张 | 按张计费 | 经济档 |
| sd2-903-720p | ¥62.6942/次 |  | 经济档 |
| seedance-2.0-480p | ¥9/次 |  | 经济档 |
| seedance-2.0-720p | ¥19.71/次 |  | 经济档 |
| seedance-2.0-fast-900-720p | ¥15.4588/次 |  | 经济档 |
| seedance-2.0-mini-900-720p | ¥13.7412/次 |  | 经济档 |
| seedream-5-lite | ¥1.1753/次 |  | 经济档 |
| seedream-5-pro | ¥1.3432/次 |  | 经济档 |
| wan2.7-i2v | ¥1.26/秒 · ¥2.1/秒 | 按时长计费（秒 × 单价） | 经济档 |
| wan2.7-image-pro | ¥1.05/张 | 按张计费 | 经济档 |
| wan2.7-t2v | ¥1.26/秒 · ¥2.1/秒 | 按时长计费（秒 × 单价） | 经济档 |
| wan3.0-video | ¥0.63/秒 · ¥2.52/秒 | 按时长计费（秒 × 单价） | 经济档 |
| wan3.0-video-prime | ¥0.945/秒 · ¥3.78/秒 | 按时长计费（秒 × 单价） | 经济档 |
| z-image-turbo | ¥0.21/张 | 按张计费 | 经济档 |
| MiniMaxH3-2k | ¥16.317/次 |  | 经济档 |
| MiniMaxH3-2k-按次 | ¥18.469/次 |  | 经济档 |
| MiniMaxH3-480p | ¥12.883/次 |  | 经济档 |
| MiniMaxH3-480p-按次 | ¥12.883/次 |  | 经济档 |
| MiniMaxH3-720p | ¥18.8939/次 |  | 经济档 |
| MiniMaxH3-720p-按次 | ¥18.8939/次 |  | 经济档 |
| gpt-image-2 | ¥0.03/张 | 按张计费 | 经济档 |
| gpt-image-2.5-flare | ¥0.03/张 | 按张计费 | 经济档 |
| gpt-image-2.5-sunburst | ¥0.03/张 | 按张计费 | 经济档 |
