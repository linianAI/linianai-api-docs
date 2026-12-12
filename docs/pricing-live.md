# LinianAPI 价格表（实时抓取）

> 数据更新时间：2026-12-12T22:23:37+0800（价格没有变化时不重写本文件）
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

| 模型 | 输入价 | 输出价 | 备注 | 可用分组 |
|---|---|---|---|---|
| claude-fable-5-2 | 9.6 | 48.0001 |  | 经济档 |
| claude-haiku-4-5-20251001 | 2.4 | 12 |  | 经济档 |
| claude-opus-4-6 | 4.8 | 24.0001 |  | Claude稳定·正价会员、经济档 |
| codex-auto-review | 2.7 | 32.4001 |  | 经济档 |
| deepseek-v4.1-flash-1017 | 0.95 | 3.8 |  | 经济档、国模官方Key、国模稳定组 |
| gemini-3.5-flash | 6 | 36 |  | 经济档 |
| glm-4.5-air | 0.76 | 5.7 | 长上下文 ≥32K tokens：¥1.14/¥7.6 | 经济档 |
| glm-4.7 | 2.85 | 13.3 | 长上下文 ≥32K tokens：¥3.8/¥15.2 | 经济档 |
| glm-5 | 3.8 | 17.1 | 长上下文 ≥32K tokens：¥5.7/¥20.9 | 经济档 |
| glm-5-turbo | 4.75 | 20.9 | 长上下文 ≥32K tokens：¥6.65/¥24.7 | 经济档 |
| glm-5.1 | 5.7 | 22.8 | 长上下文 ≥32K tokens：¥7.6/¥26.6 | 经济档 |
| glm-5.3-flashx | 0.96 | 3.36 |  | 经济档、国模官方Key、国模稳定组 |
| glm-5.3-prime | 15.84 | 55.44 |  | 经济档、国模官方Key |
| glm-5.4 | 1.386 | 4.3562 |  | 经济档、国模官方Key |
| grok-4.7-build-fast | 1.92 | 5.76 |  | 经济档、Grok·飞宇线 |
| kimi-k2.6 | 6.175 | 25.651 |  | 经济档 |
| kimi-k2.7-code | 6.175 | 25.651 |  | 经济档 |
| kimi-k2.7-code-highspeed | 12.35 | 51.3019 |  | 经济档 |
| kimi-k3.1-pro-highspeed | 12.48 | 65.2829 |  | 经济档、国模官方Key、国模稳定组 |
| claude-fable-5 | 12 | 60 |  | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude纯血·Vertex官方、经济档 |
| claude-fable-5-1 | 12 | 60 |  | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude纯血·Vertex官方、经济档 |
| claude-haiku-5-5 | 0.24 | 1.2 | 长上下文 ≥100K tokens：¥0.6/¥3 | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-opus-4-7 | 4.8 | 24.0001 |  | Claude纯血·AWS、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-opus-4-8 | 4.8 | 24.0001 |  | Claude纯血·AWS、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-opus-5 | 4.8 | 24.0001 |  | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-opus-5-5 | 3.84 | 19.2 |  | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-sonnet-4-6 | 2.88 | 14.4001 |  | Claude纯血·AWS、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-sonnet-5 | 1.92 | 9.6 |  | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| claude-sonnet-5-5 | 1.92 | 9.6 |  | Claude纯血·AWS、Claude纯血·Max毛子、Claude纯血·Max真签、Claude稳定·正价会员、Claude纯血·Vertex官方、经济档 |
| gemini-3-flash-preview | 2 | 12 |  | 经济档 |
| gemini-3.1-pro-preview | 8 | 48 |  | 经济档 |
| gemini-3.6-flash | 3 | 15 |  | 经济档 |
| gemini-3.8-flash | 3 | 15 |  | 经济档 |
| gemini-4-argon | 16 | 80 |  | 经济档 |
| gemini-4-carbon | 16 | 80 |  | 经济档 |
| gemini-4-hydrogen | 6 | 30 |  | 经济档 |
| gemini-4-neon | 12 | 60 |  | 经济档 |
| kimi-k3 | 9.6 | 48.0001 |  | 经济档、国模官方Key、国模稳定组 |
| kimi-k3.1-pro | 6.24 | 32.6415 |  | 经济档、国模官方Key、国模稳定组 |
| gpt-5.6-sol | 1.4994 | 8.9965 |  | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-5.6-terra | 0.6001 | 3.6004 |  | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6-astra | 1.8 | 9 |  | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6-sol | 0.6001 | 3.0003 |  | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.1-sol | 0.6001 | 3.0003 |  | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.1-terra | 0.3504 | 1.752 |  | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.2-astra | 1.44 | 7.2001 |  | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.2-sol | 0.6001 | 3.0003 |  | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·Pro不降智、GPT纯血·企业组、GPT稳定·极速 |
| gpt-6.3-astra | 4.08 | 20.4 | 长上下文 ≥272K tokens：¥8.16/¥30.6 | 经济档、GPT纯血·官方Key、GPT稳定·Pro、GPT稳定·极速 |
| deepseek-v4-pro | 0.65 | 1.95 |  | 经济档、国模官方Key、国模稳定组 |
| deepseek-v4.1-flash | 0.95 | 3.8 |  | 经济档、国模官方Key、国模稳定组 |
| glm-5.2 | 7.6 | 26.6 |  | 经济档 |
| glm-5.3 | 7.6 | 26.6 |  | 经济档、国模官方Key、国模稳定组 |
| glm-5.3-flash | 0.76 | 2.66 |  | 经济档、国模官方Key、国模稳定组 |
| grok-4.5 | 0.96 | 2.88 |  | 经济档 |
| grok-4.6 | 0.96 | 2.88 |  | 经济档 |
| grok-4.7 | 0.96 | 2.88 |  | 经济档 |

**分时计价模型**（工作日高峰/闲时不同价）：

| 模型 | 价格（元 / 100 万 tokens，输入/输出） | 可用分组 |
|---|---|---|
| deepseek-flash | 高峰 ¥1.8771/¥7.5085 · 闲时 ¥0.9386/¥3.7543 | 经济档、国模官方Key、国模稳定组 |

## 按次计费模型（图片 / 视频）

| 模型 | 价格 | 说明 | 可用分组 |
|---|---|---|---|
| happywan | ¥0.3103/秒 · ¥0.63/秒 · ¥1.2498/秒 | 按时长计费（秒 × 单价） | 经济档 |
| happywan-prime | ¥0.4701/秒 · ¥0.9402/秒 · ¥1.8798/秒 | 按时长计费（秒 × 单价） | 经济档 |
| kling-image-3.0 | ¥0.22/张 | 按张计费 | 经济档 |
| nano-banana-2 | ¥1.26/张 | 按张计费 | 经济档 |
| nano-banana-2.1 | ¥1.44/张 | 按张计费 | 经济档 |
| wan2.7-i2v | ¥0.6256/秒 · ¥1.0432/秒 | 按时长计费（秒 × 单价） | 经济档 |
| wan3.0-video | ¥0.3132/秒 · ¥0.6256/秒 · ¥1.2512/秒 | 按时长计费（秒 × 单价） | 经济档 |
| z-image-turbo | ¥0.21/张 | 按张计费 | 经济档 |
| gemini-3-pro-image-preview | ¥1.32/张 | 按张计费 | 经济档 |
| MiniMaxH3-2k-按次 | ¥18.469/次 |  | 经济档 |
| MiniMaxH3-720p-按次 | ¥18.8939/次 |  | 经济档 |
| gpt-image-2 | ¥0.33/张 | 按张计费 | 经济档 |
| gpt-image-2.5-flare | ¥0.33/张 | 按张计费 | 经济档 |
| gpt-image-2.5-sunburst | ¥0.33/张 | 按张计费 | 经济档 |
| gpt-image-2.6-flare | ¥0.33/张 | 按张计费 | 经济档 |
| gpt-image-2.6-sunburst | ¥0.33/张 | 按张计费 | 经济档 |
