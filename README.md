# LinianAPI

LinianAPI 是一个 AI API 中转服务，提供 OpenAI 兼容接口。国内可直连，无需代理。

- 接口地址（Base URL）：`https://api.linianai.com/v1`
- 协议兼容：OpenAI API 格式（`/v1/chat/completions` 等）
- 国内直连：无需代理 / VPN

## 快速开始

1. **注册**：在官网注册账号。
2. **充值**：最低充值 ¥1 起。
3. **创建令牌（Token）**：在控制台创建一个 API Key。
4. **选择分组**：分组即渠道档位，当前各分组同价，只影响可用线路与稳定性（见下文「分组说明」）。
5. **调用**：把 Base URL 换成 `https://api.linianai.com/v1`、API Key 换成你的令牌、模型名换成对应模型即可。

## 分组说明（档位）

LinianAPI 用「分组」区分渠道档位。**当前各分组同价**（group_ratio 全为 1），分组只代表可用线路与稳定性，不影响单价。默认分组为「经济档」。

| 分组 | 说明 |
|---|---|
| 经济档 | 默认分组，性价比入门 |
| Claude稳定·正价会员 | Claude 稳定通道 |
| Claude纯血·Max毛子 | Claude 纯血通道 |
| Claude纯血·Max真签 | Claude 纯血通道 |
| Claude纯血·Vertex官方 | Claude 纯血通道 |
| Claude纯血·AWS | Claude 纯血通道 |
| GPT稳定·Pro不降智 | GPT 稳定通道 |
| GPT稳定·Pro | GPT 稳定通道 |
| GPT稳定·极速 | GPT 稳定通道 |
| GPT纯血·企业组 | GPT 纯血通道 |
| GPT纯血·官方Key | GPT 纯血通道 |
| 国模稳定组 | 国产模型稳定通道 |
| 国模官方Key | 国产模型官方通道 |
| Grok·飞宇线 | Grok 通道 |

完整价格见 [`docs/pricing-live.md`](docs/pricing-live.md)（由线上接口实时抓取生成）。

## 计费方式

- 按实际 tokens 计费（输入 + 输出），调用失败不扣费。
- 人民币价 = 模型系数 × 2 × 7.3（元 / 100 万 tokens 输入）；输出价 = 输入价 × completion_ratio。
- 图片 / 视频等按次计费的模型按张、按次或按时长计费，单价见价格表。

完整价格表：`docs/pricing-live.md`（由线上接口实时抓取生成）。
逐笔对账方法与日志字段见 [计费与扣费核对](docs/billing.md)。

## 接口文档

- [API 接口说明](docs/api-reference.md)：OpenAI / Anthropic 兼容、流式输出、错误码、重试建议。
- 接口地址：`https://api.linianai.com/v1`；Claude 原生格式为 `https://api.linianai.com/v1/messages`。

## 返利规则

- 被邀请人**首次充值**金额的 **25%** 返给邀请人（按邀请人设置的返利模式，现金或推广额度）。
- 推广额度可转入余额。
- 现金返利满 ¥100 可通过客服 QQ 提现。

## 新用户福利

- 注册即送 **¥0.3** 体验额度，可直接试用任意按量模型。

## 客服

- 支持 QQ：`3690275016`

## 支付方式

- 支付宝、微信（国内）
- USDT（TRC20，海外用户）—— 步骤与注意事项见 [USDT 充值指南](docs/usdt.md)

## 客户端配置指南

- [Claude Code](docs/claude-code.md)
- [Cursor](docs/cursor.md)
- [Cherry Studio](docs/cherry-studio.md)

## 怎么选 AI API 中转站

见 [选型指南](docs/how-to-choose.md)：价格透明度、计费口径、失败扣费、稳定性与售后的 6 项检查清单。

## 常见问题

见 [FAQ.md](FAQ.md)。
