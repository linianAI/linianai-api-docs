# API 接口说明（OpenAI / Anthropic 兼容）

狸念API 对外只暴露一个域名：**`https://api.linianai.com`**。OpenAI 兼容接口挂在 `/v1` 下，Anthropic 原生接口是 `/v1/messages`。换掉 Base URL 和 API Key，原有代码不用改。

## 鉴权

| 协议 | 请求头 |
|---|---|
| OpenAI 兼容 | `Authorization: Bearer sk-你的令牌` |
| Anthropic 原生 | `x-api-key: sk-你的令牌`<br>`anthropic-version: 2023-06-01` |

令牌在控制台「令牌」页创建，可以给每个项目单独建一个，方便限额和停用。令牌就是计费与限流的单位：日志、余额、分组都挂在它上面。

## 支持的接口

| 方法 | 路径 | 用途 | 协议 |
|---|---|---|---|
| `GET` | `/v1/models` | 列出当前可调用模型 | OpenAI |
| `POST` | `/v1/chat/completions` | 对话 / 流式输出 / 工具调用 | OpenAI |
| `POST` | `/v1/responses` | Responses 风格调用 | OpenAI |
| `POST` | `/v1/messages` | 对话（Claude 原生格式） | Anthropic |
| `POST` | `/v1/embeddings` | 文本向量 | OpenAI |
| `POST` | `/v1/images/generations` | 文生图 | OpenAI |
| `POST` | `/v1/audio/speech` | 语音合成 | OpenAI |

模型名以[价格表](pricing.html)为准。写错模型名不会「自动降级」，会直接返回错误——这是故意的，避免你以为在跑 A 模型、实际被路由到 B 模型。

## OpenAI 兼容调用

```bash
curl https://api.linianai.com/v1/chat/completions \
  -H "Authorization: Bearer $LINIAN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-5.6-luna",
    "messages": [{"role": "user", "content": "用一句话解释什么是 token"}],
    "stream": false
  }'
```

Python（官方 openai SDK，只改两行）：

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.linianai.com/v1",
    api_key="sk-你的令牌",
)
resp = client.chat.completions.create(
    model="claude-sonnet-4-5",
    messages=[{"role": "user", "content": "你好"}],
)
print(resp.choices[0].message.content)
```

流式输出把 `stream=True` 打开即可，返回标准 SSE：

```python
stream = client.chat.completions.create(
    model="deepseek-v4.1-flash",
    messages=[{"role": "user", "content": "写一个 Python 快速排序"}],
    stream=True,
)
for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
```

## Anthropic 原生调用（Claude）

Anthropic SDK 会自动在 `base_url` 后面拼 `/v1/messages`，所以这里填**不带 `/v1`** 的域名：

```python
from anthropic import Anthropic

client = Anthropic(
    base_url="https://api.linianai.com",
    api_key="sk-你的令牌",
)
msg = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "你好"}],
)
print(msg.content[0].text)
```

Claude Code 等工具的配置方式见 [Claude Code 接入指南](claude-code.html)。

## 兼容参数

对话接口透传以下常规参数，具体是否生效取决于上游模型：

| 参数 | 说明 |
|---|---|
| `model` | 必填，模型名 |
| `messages` | 必填，`role` + `content` 数组 |
| `stream` | `true` 时返回 SSE 流 |
| `temperature` / `top_p` | 采样参数 |
| `max_tokens` | 输出上限 |
| `stop` | 停止词 |
| `tools` / `tool_choice` | 函数调用（模型支持时可用） |

不支持某参数时，通常会被忽略而不是报错；如果你依赖某个参数，建议先用小请求验证一次。

## 错误响应

错误统一返回 JSON，并带 `request id`，排查和退款都用它：

```json
{
  "error": {
    "message": "Invalid token (request id: 20261207163936...)",
    "type": "new_api_error"
  }
}
```

| 状态码 | 常见原因 | 处理 |
|---|---|---|
| 401 | 令牌无效、被停用或额度耗尽 | 检查 `Authorization`，到控制台看令牌状态 |
| 400 | 参数错误、模型名不存在 | 对照价格表核对 `model` |
| 403 | 分组无权使用该模型、令牌/账号被限制、余额不足 | 换分组、检查余额或联系客服 |
| 429 | 触发限流或并发上限 | 指数退避重试；长期需要更高并发找客服 |
| 5xx | 上游通道异常、超时 | 稍后重试或换同价位模型；**失败不扣费** |

## 重试建议

- 5xx 与超时：退避重试 2–3 次（1s / 2s / 4s），仍失败就换模型。
- 429：不要立刻重试，先退避；并发打满时重试只会更糟。
- 401/400：重试没有意义，先修请求。

## 计费

每次调用的扣费明细在控制台「日志」里，`quota` 与人民币的换算、缓存与失败退款规则见[计费与对账说明](billing.html)。实时单价见[价格表](pricing.html)。
