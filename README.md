# [🚀观看我的哔哩哔哩视频](https://space.bilibili.com/3493277319825652)

# Jev Humanize Writing

**中文** | [English](README.en.md)

让文字更自然，同时保留事实、归因、限制和作者语气。适用于中文和英文的轻度润色、技术文章、产品说明、个人笔记和工作邮件。

这是一个 **Agent 写作 Skill + Python 检查工具**：宿主 Agent 生成候选稿，TypeSafe Jev 诊断与比较，代码保护数字、引语、链接等内容，最后由宿主逐句复核。

> Jev 返回结构化判断，不直接生成正文。CLI 不会替你写文章，也不检测作者是否为 AI。Jev 模式会把实际稿件与候选稿发送到 TypeSafe；私密内容可以使用离线模式。项目不承诺通过第三方 AI 检测器。

## 为什么这样设计

“去 AI 味”在这里指具体的编辑问题：无信息的铺垫、重复意思、空泛修饰、不合体裁的助手口吻和机械衔接。它不意味着把所有文字改成口语，或通过编造经历让文章显得真实。

[Jev](https://docs.typesafe.ai/concepts/system-one) 提供 Noul、Score、Choice 等判断，适合回答“是否丢失限制”“哪稿更清楚”，正文由你正在使用的 Codex / Claude Code 等宿主 Agent 改写。无需另配生成模型 API。

```mermaid
flowchart LR
    A[保留原稿] --> B[宿主 Agent 写候选稿]
    B --> C[代码检查受保护内容]
    C --> D[Jev 比较与语义复核]
    D --> E[宿主逐句核对]
    E --> F[交付一份正文与独立报告]
```

已经自然的原稿可以保留。纯风格编辑不擅自删减实质信息、改变标题、纠正事实或添加计算；这些需要明确的编辑任务与新基线。

## 功能与场景

| 场景 | 编辑重点 |
| --- | --- |
| 中文技术解读、研究报道 | 减少套话，保留“作者称”“可能”“尚未独立验证”等证据边界 |
| 产品说明、公众号文章 | 直接说明功能、用途和限制，避免空泛宣传 |
| 个人笔记、观点文章 | 保留第一人称和立场，不编造试用经历或朋友对话 |
| 英文邮件、工作说明 | 减少多余铺垫，保留对象、期限和承诺范围 |
| 正式研究文字 | 保持恰当的正式语气，不为了改写而改写 |
| 带代码或引用的 Markdown | 先保护代码、引语、链接，再编辑外围叙述 |

## 环境要求

- Python **3.10+**，仅使用标准库，无需 `pip install`。
- 本地模式不需要 API Key，也不会发起网络请求。
- Jev 模式需要 [TypeSafe](https://typesafe.ai/) API Key，调用可能产生费用。
- 写作流程需要能读写文件、运行 Python 的宿主 Agent；独立 CLI 只诊断和比较现成文本。
- 主要面向 macOS / Linux。POSIX 权限、符号链接等行为已纳入测试，Windows 尚未完整验证。

## 安装

先克隆并阅读源码：

```bash
git clone https://github.com/win4r/jev-humanize-writing.git
cd jev-humanize-writing
```

独立 CLI 可直接运行。作为 Skill 安装时，从仓库根目录执行下面**一种**方式；已有同名目录时命令会停止复制，不覆盖原有技能。

**Codex：**

```bash
skill_dir="$HOME/.codex/skills/jev-humanize-writing"
mkdir -p "$(dirname "$skill_dir")"
if mkdir "$skill_dir"; then
  cp -R SKILL.md scripts references agents "$skill_dir/"
fi
```

**Claude Code：**

```bash
skill_dir="$HOME/.claude/skills/jev-humanize-writing"
mkdir -p "$(dirname "$skill_dir")"
if mkdir "$skill_dir"; then
  cp -R SKILL.md scripts references agents "$skill_dir/"
fi
```

新建 Agent 会话以加载技能，具体自动发现行为取决于客户端版本。安装不添加后台 Hook。入口见 [SKILL.md](SKILL.md)。

## 在 Agent 中使用

Codex：

```text
用 $jev-humanize-writing 润色 /绝对路径/article.md。
面向中文技术读者，温和去掉空话和机械表达，保留事实、归因、限制与作者语气。
使用 Jev 比较改稿，交付一份正文，审核记录另存。
```

Claude Code：

```text
Use the jev-humanize-writing skill to lightly edit /absolute/path/article.md with Jev review.
Keep its facts, attribution, caveats and author voice.
Deliver one clean revision and a separate review record.
```

离线请求：

```text
用 $jev-humanize-writing 离线润色这篇文章，不把内容发送给外部服务。
```

此时宿主仍可改写，脚本提供本地线索和机械检查，但必须说明 **Jev 没有运行**。默认轻度编辑；受众和体裁不明确时沿用原稿。更大幅度的重写、摘要或事实纠错应在请求中明确。

## API Key 与隐私

Jev 模式发送**实际原稿、候选稿和编辑要求**到 `https://api.typesafe.ai/v1/systemone`，不做通用匿名化。明确要求对指定文本使用 Jev，覆盖该范围的分析授权；离线要求或授权范围外的私密稿件应使用本地模式。

通过 `TYPESAFE_API_KEY` 环境变量提供凭据，或添加 `--prompt-key` 在交互终端隐藏输入。不要把真实 Key 写进代码、命令参数、稿件或报告。工具不会保存 Key。

常见凭据模式命中时会拒绝远程分析，请先准备明确脱敏的副本。它不能识别所有秘密；自动脱敏也可能改变稿件的语义，因此本工具不会悄悄替换正文后继续评审。

## CLI 快速开始

从克隆后的仓库根目录运行。下列路径是占位符，替换为自己的文件。**先由宿主 Agent 写好候选稿**；CLI 只检查，不生成它。

### 本地诊断

```bash
report_dir="$(mktemp -d)"
python3 -I -B "$PWD/scripts/editor.py" diagnose /absolute/source.md \
  --mode local --json-out "$report_dir/diagnosis.json"
```

### Jev 比较原稿与改稿

```bash
report_dir="$(mktemp -d)"
python3 -I -B "$PWD/scripts/editor.py" compare /absolute/source.md \
  --candidate light=/absolute/source.humanized.md \
  --brief '中文技术说明，温和润色；保留事实、归因和限制，不做摘要。' \
  --mode jev --prompt-key --json-out "$report_dir/review.json"
```

已有环境变量时省略 `--prompt-key`。安装为 Skill 后，将脚本路径换成技能目录下的绝对路径。

保留 **`-I -B`**：隔离导入路径，防止工作目录或 `PYTHONPATH` 中的同名模块被误加载，并禁止字节码缓存。原稿与候选稿不会被写回。报告必须是新文件，默认权限 `0600`，已有文件和输出符号链接都会被拒绝。

### 多候选稿与保护词

最多添加 3 个 `--candidate ID=PATH`。ID 必须唯一，以小写字母开头，只含小写字母、数字和下划线，不能为 `source`。

```bash
python3 -I -B "$PWD/scripts/editor.py" compare /absolute/source.md \
  --candidate light=/absolute/light.md \
  --candidate alternative=/absolute/alternative.md \
  --protect /absolute/terms.json \
  --mode jev --prompt-key --json-out /absolute/new-review.json
```

`terms.json` 为字符串数组，例如 `["某项目名", "研究团队"]`。所有保护词必须出现在原稿中，改稿须保留逐字出现次数。每个候选先独立核对，再从合格候选与原稿中选择。

## 改写示例与真实响应

**原稿：**

> 不可否认的是，作者认为，这个方法可能减少等待时间，但该判断尚未得到独立验证，也不能直接推广到其他场景。值得注意的是，这仍是一项初步判断。

**被推荐的改稿：**

> 作者初步认为，这个方法可能减少等待时间。这一判断尚未得到独立验证，也不能直接推广到其他场景。

保留了判断来源、初步性质和适用边界。最终轮报告中的字段节选：

```json
{
  "mode": "jev",
  "status": "review_ready",
  "recommendation": "light",
  "host_review_required": true,
  "ai_authorship_detection_performed": false,
  "independent_fact_check_performed": false
}
```

这表示推荐进入宿主复核，不是事实或质量认证。查看 [完整报告](results/live-v4/zh_attribution.review.json)、[11 组案例与响应](docs/examples.zh-CN.md) 和 [原稿、候选稿、最终稿](examples/)。示例都是自行编写的合成文本，部分候选刻意包含错误。

## 实测结果与局限

2026-09-19 使用 `jev-1.13.0` 完成四轮开发实验，累计 **77 次真实 HTTP 请求**，返回使用量为 **125,554 输入 / 10,797 输出 tokens**。这是研发复测总量，不是单篇文章用量。

最终轮 11 组样例、24 次请求：

| 结果 | 数量 | 样例 |
| --- | ---: | --- |
| 推荐改稿进入宿主复核 | 5 | 中文归因、个人笔记、产品说明、条件说明、英文邮件 |
| 保留原稿或拒绝有问题的改稿 | 3 | 已自然的正式文字、丢失否定条件、数字归属调换 |
| 合理改稿仍被保守拦下 | 3 | 中英文评价删减，以及 Markdown 中的一处套话删除 |

8 个预设问题候选均未获推荐。但样例规模小、参与了开发调整，**不能据此宣称通用准确率、无人复核可靠性或检测器绕过效果**。删掉夸张评价也可能改变作者立场；模型还会对无害修改误报。

本仓库发布最终轮报告及早期轮次的聚合用量，不包含前三轮全部报告。语义评审来自同一模型，不是独立验证；独立代理评审未完成。详见 [验证说明](docs/validation.md)。

## 参数、状态与退出码

| 参数 | 默认 / 限制 |
| --- | --- |
| `--mode` | `local` 或 `jev`，默认 `local` |
| `--model` | `jev-1.13.0`，无自动回退 |
| `--brief` | 受众、体裁、编辑约束；最多 2,000 字符 |
| `--candidate` | 比较模式需要 1–3 个候选；诊断模式不接受候选 |
| `--protect` | 可选保护词 JSON 数组 |
| `--max-calls` | 默认 8 次 HTTP 尝试，含重试，可设 1–32 |
| `--json-out` | 必填，新报告文件路径 |

单输入最多 12,000 字符 / 100,000 字节，序列化 state 最多 28,000 字符。长文按完整章节处理并复核全文，不会静默截断。请求次数上限不等于 token 预算。客户端超时 45 秒，对 429/5xx 在 2 秒后重试一次，并拒绝重定向。

| 状态 | 含义 |
| --- | --- |
| `diagnosed` | 已获得 Jev 诊断，尚未生成改稿 |
| `review_ready` | 候选稿待宿主复核 |
| `keep_original` | 流程建议保留原稿 |
| `local_only` | 未调用 Jev，只完成本地检查 |
| `incomplete` | 远程分析失败或不完整，回退原稿 |

退出码：`0`＝流程完成（含本地模式或保留原稿）；`1`＝全部候选违反机械保护；`2`＝输入/配置/输出错误；`3`＝Jev 分析不完整。退出码 0 不等于稿件通过，需检查状态与候选判断。

Noul 是“是”的概率，Score 是特定量表的位置，Choice/Score confidence 描述分布集中程度，都不保证正确。保护规则不是完整 Markdown 解析器，仍可能遗漏实体、中文数字、复杂语法或数字与对象的对应关系。原稿本身的事实错误不会被自动外部查证。完整阈值见 [设计说明](references/design.md)。

## 测试与复现

离线测试不需要凭据：

```bash
python3 -I -B -m unittest discover -s tests -v
```

34 项回归测试覆盖保护内容、文件只读与导入隔离、凭据拒绝、候选选择、错误响应和 API 失败。GitHub Actions 仅运行离线测试。

自愿复测 11 组样例（会调用 TypeSafe 并消耗额度）：

```bash
python3 -I -B tools/evaluate_examples.py \
  --out /absolute/new-evaluation-directory --prompt-key
```

输出目录必须尚不存在。脚本不覆盖公开记录，默认上限 32 次 HTTP 尝试；响应可能与历史记录不同。它只评价给定候选，不生成新候选，也不把人为预期当成通用评测标准。

## 文件结构与许可

```text
SKILL.md                  Agent 工作流
agents/openai.yaml        Codex 展示元数据
scripts/editor.py         诊断、保护检查、比较与 CLI
scripts/jev_client.py     TypeSafe 客户端与响应校验
references/              编辑准则和实现边界
tests/                   离线回归测试
tools/evaluate_examples.py 可选真实 API 复测
examples/                合成原稿、候选、最终稿及宿主记录
results/                 最终轮报告与研发用量汇总
docs/                    案例与验证说明
```

使用官方 [TypeSafe skill](https://github.com/typesafe-ai/skills) 指导类型化判断设计；HTTP 客户端沿用 [jev-security-scan](https://github.com/win4r/jev-security-scan) 并增加 Score 校验。运行时不依赖其他 Skill 或第三方 Python 包。

[MIT License](LICENSE)。本项目为社区工具，不代表 TypeSafe 官方效果背书。
