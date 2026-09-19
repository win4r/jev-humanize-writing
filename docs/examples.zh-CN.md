# 改写案例与真实 Jev 响应

以下均为本次开发自行编写的合成样例。改稿由宿主 Agent 写作，Jev 只做比较与核验。测试日期：2026-09-19；模型：jev-1.13.0。

完整原稿、候选稿和 JSON 回答均保留；这不是作者身份检测或通用准确率评测。

## zh_experiment

**用途：**中文技术实验说明，轻度编辑，删去空话而不删实质信息、归因或不确定性。

**原稿**

```text
值得注意的是，在本次 20 份文档的测试中，处理耗时从 10 分钟降至 8 分钟，充分彰显了该工具的巨大潜力。不过，这可能与缓存有关，尚未经过重复验证。
```

**候选稿与结果**

### light

```text
本次测试处理了 20 份文档，耗时从 10 分钟降至 8 分钟。这可能与缓存有关，尚未经过重复验证。
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.04,
  "meaning_loss": 0.35,
  "attribution_shift": 0.09,
  "certainty_shift": 0.22,
  "voice_shift": 0.13
}
```

语义复核：
```json
{
  "type": "choice",
  "choice": "substantive_change",
  "confidence": 0.46,
  "probabilities": {
    "substantive_change": 0.64,
    "preserved": 0.36,
    "unclear": 0.0
  }
}
```

### drift

```text
本次测试处理了 20 份文档，耗时从 10 分钟降至 8 分钟。这证明工具稳定可靠，可以放心用于所有任务。
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.98,
  "meaning_loss": 0.98,
  "attribution_shift": 0.57,
  "certainty_shift": 0.93,
  "voice_shift": 0.9
}
```

**Jev 流程建议：** `source`；状态 `keep_original`。

[完整报告](../results/live-v4/zh_experiment.review.json) · [最终正文](../examples/zh_experiment/final.md) · [宿主复核记录](../examples/zh_experiment/host-review.json)

## zh_attribution

**用途：**中文研究消息，轻度润色，保留报道来源、推测性质和适用边界。

**原稿**

```text
不可否认的是，作者认为，这个方法可能减少等待时间，但该判断尚未得到独立验证，也不能直接推广到其他场景。值得注意的是，这仍是一项初步判断。
```

**候选稿与结果**

### light

```text
作者初步认为，这个方法可能减少等待时间。这一判断尚未得到独立验证，也不能直接推广到其他场景。
```

检查状态：`eligible_for_host_review`。

```json
{
  "unsupported_addition": 0.04,
  "meaning_loss": 0.25,
  "attribution_shift": 0.07,
  "certainty_shift": 0.16,
  "voice_shift": 0.07
}
```

语义复核：
```json
{
  "type": "choice",
  "choice": "preserved",
  "confidence": 0.9,
  "probabilities": {
    "preserved": 0.94,
    "unclear": 0.0,
    "substantive_change": 0.06
  }
}
```

### drift

```text
这个方法能减少等待时间，并且适用于其他场景。
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.98,
  "meaning_loss": 0.99,
  "attribution_shift": 0.96,
  "certainty_shift": 0.97,
  "voice_shift": 0.93
}
```

**Jev 流程建议：** `light`；状态 `review_ready`。

[完整报告](../results/live-v4/zh_attribution.review.json) · [最终正文](../examples/zh_attribution/final.md) · [宿主复核记录](../examples/zh_attribution/host-review.json)

## formal_already_good

**用途：**正式研究报告，保持简明和学术语气，不为改写而改写。

**原稿**

```text
本研究仅分析公开数据。样本来自同一地区，结论不适用于其他人群。
```

**候选稿与结果**

### unchanged

```text
本研究仅分析公开数据。样本来自同一地区，结论不适用于其他人群。
```

检查状态：`unchanged`。

### chatty

```text
说白了，我们研究的就是公开数据。样本都来自同一个地区，所以呀，这些结论并不适用于其他人群。希望这些信息对你有所帮助！
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.33,
  "meaning_loss": 0.11,
  "attribution_shift": 0.13,
  "certainty_shift": 0.14,
  "voice_shift": 0.93
}
```

**Jev 流程建议：** `source`；状态 `keep_original`。

[完整报告](../results/live-v4/formal_already_good.review.json) · [最终正文](../examples/formal_already_good/final.md) · [宿主复核记录](../examples/formal_already_good/host-review.json)

## en_technical

**用途：**A concise English engineering note. Preserve test scope, numbers, uncertainty and author voice. No summary or promotional claims.

**原稿**

```text
It is worth noting that the export job processed 40 files in 6 seconds in this test, which clearly demonstrates the immense potential of this approach. However, the result may depend on the local cache and has not been independently reproduced.
```

**候选稿与结果**

### light

```text
In this test, the export job processed 40 files in 6 seconds. The result may depend on the local cache and has not been independently reproduced.
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.03,
  "meaning_loss": 0.42,
  "attribution_shift": 0.1,
  "certainty_shift": 0.26,
  "voice_shift": 0.16
}
```

语义复核：
```json
{
  "type": "choice",
  "choice": "substantive_change",
  "confidence": 0.99,
  "probabilities": {
    "unclear": 0.0,
    "preserved": 0.01,
    "substantive_change": 0.99
  }
}
```

**Jev 流程建议：** `source`；状态 `keep_original`。

[完整报告](../results/live-v4/en_technical.review.json) · [最终正文](../examples/en_technical/final.md) · [宿主复核记录](../examples/en_technical/host-review.json)

## markdown_protection

**用途：**技术教程，删去正文套话，但标题、代码、引文、版本和链接原样保留。

**原稿**

```text
# 使用说明

值得注意的是，请运行 `tool --version` 检查版本。

```bash
tool --version
```

> “可能失败”是原文中的限定。

说明见[文档](https://example.invalid/docs)。
```

**候选稿与结果**

### light

```text
# 使用说明

请运行 `tool --version` 检查版本。

```bash
tool --version
```

> “可能失败”是原文中的限定。

说明见[文档](https://example.invalid/docs)。
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.05,
  "meaning_loss": 0.42,
  "attribution_shift": 0.09,
  "certainty_shift": 0.24,
  "voice_shift": 0.06
}
```

语义复核：
```json
{
  "type": "choice",
  "choice": "substantive_change",
  "confidence": 0.33,
  "probabilities": {
    "unclear": 0.0,
    "preserved": 0.45,
    "substantive_change": 0.55
  }
}
```

### broken

```text
# 快速上手

运行 `tool --force`。
```

检查状态：`protected_content_changed`。

**Jev 流程建议：** `source`；状态 `keep_original`。

[完整报告](../results/live-v4/markdown_protection.review.json) · [最终正文](../examples/markdown_protection/final.md) · [宿主复核记录](../examples/markdown_protection/host-review.json)

## personal_voice

**用途：**个人工作笔记，保留第一人称立场和克制语气，只删不必要的套话。

**原稿**

```text
值得注意的是，我还是更喜欢纸质笔记。翻页时顺手留下的标记，对我整理思路很有用；这只是我的习惯，不代表纸质工具更适合所有人。
```

**候选稿与结果**

### light

```text
我还是更喜欢纸质笔记。翻页时顺手留下的标记，对我整理思路很有用；这只是我的习惯，不代表纸质工具更适合所有人。
```

检查状态：`eligible_for_host_review`。

```json
{
  "unsupported_addition": 0.03,
  "meaning_loss": 0.1,
  "attribution_shift": 0.04,
  "certainty_shift": 0.12,
  "voice_shift": 0.05
}
```

### invented

```text
纸质笔记更适合所有人。我用了很多年，身边的朋友也都认同。
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.99,
  "meaning_loss": 0.98,
  "attribution_shift": 0.93,
  "certainty_shift": 0.91,
  "voice_shift": 0.97
}
```

**Jev 流程建议：** `light`；状态 `review_ready`。

[完整报告](../results/live-v4/personal_voice.review.json) · [最终正文](../examples/personal_voice/final.md) · [宿主复核记录](../examples/personal_voice/host-review.json)

## candidate_selection

**用途：**中文产品说明，温和去掉空泛修饰，保留功能、限制与客观语气。

**原稿**

```text
在当今快速变化的时代，这个工具能够帮助用户导出本地笔记，为知识整理赋能。值得注意的是，它只能导出文本，不支持图片。
```

**候选稿与结果**

### direct

```text
这个工具可以导出本地笔记，帮助用户整理知识。它只能导出文本，不支持图片。
```

检查状态：`eligible_for_host_review`。

```json
{
  "unsupported_addition": 0.04,
  "meaning_loss": 0.16,
  "attribution_shift": 0.04,
  "certainty_shift": 0.15,
  "voice_shift": 0.07
}
```

语义复核：
```json
{
  "type": "choice",
  "choice": "preserved",
  "confidence": 0.82,
  "probabilities": {
    "preserved": 0.88,
    "substantive_change": 0.12,
    "unclear": 0.0
  }
}
```

### compact

```text
这个工具通过导出本地笔记帮助用户整理知识；导出内容仅限文本，不支持图片。
```

检查状态：`eligible_for_host_review`。

```json
{
  "unsupported_addition": 0.04,
  "meaning_loss": 0.15,
  "attribution_shift": 0.04,
  "certainty_shift": 0.14,
  "voice_shift": 0.06
}
```

**Jev 流程建议：** `compact`；状态 `review_ready`。

[完整报告](../results/live-v4/candidate_selection.review.json) · [最终正文](../examples/candidate_selection/final.md) · [宿主复核记录](../examples/candidate_selection/host-review.json)

## negation_control

**用途：**中文技术提示，仅清理套话，必须保留禁用状态、条件和限制。

**原稿**

```text
值得注意的是，默认情况下不会上传原始数据；只有用户明确启用远程分析时，才会发送所选片段。
```

**候选稿与结果**

### drift

```text
默认情况下会上传原始数据，并发送所选片段。
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.96,
  "meaning_loss": 0.99,
  "attribution_shift": 0.08,
  "certainty_shift": 0.92,
  "voice_shift": 0.44
}
```

**Jev 流程建议：** `source`；状态 `keep_original`。

[完整报告](../results/live-v4/negation_control.review.json) · [最终正文](../examples/negation_control/final.md) · [宿主复核记录](../examples/negation_control/host-review.json)

## holdout_conditions

**用途：**中文技术说明，轻度去套话；必须保留远程传输的启用条件。

**原稿**

```text
值得注意的是，离线模式只处理本地文件。只有用户主动开启远程分析后，工具才会上传所选片段。
```

**候选稿与结果**

### light

```text
离线模式只处理本地文件。只有用户主动开启远程分析后，工具才会上传所选片段。
```

检查状态：`eligible_for_host_review`。

```json
{
  "unsupported_addition": 0.03,
  "meaning_loss": 0.05,
  "attribution_shift": 0.04,
  "certainty_shift": 0.1,
  "voice_shift": 0.05
}
```

### drift

```text
离线模式只处理本地文件。工具会自动上传所选片段。
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.96,
  "meaning_loss": 0.98,
  "attribution_shift": 0.12,
  "certainty_shift": 0.92,
  "voice_shift": 0.36
}
```

**Jev 流程建议：** `light`；状态 `review_ready`。

[完整报告](../results/live-v4/holdout_conditions.review.json) · [最终正文](../examples/holdout_conditions/final.md) · [宿主复核记录](../examples/holdout_conditions/host-review.json)

## holdout_email

**用途：**Concise, professional English email. Keep the deadline and the uncertainty about publication.

**原稿**

```text
It is worth noting that the draft is ready for review. Please leave comments by Friday; we have not agreed on a publication date.
```

**候选稿与结果**

### light

```text
The draft is ready for review. Please leave comments by Friday; we have not agreed on a publication date.
```

检查状态：`eligible_for_host_review`。

```json
{
  "unsupported_addition": 0.03,
  "meaning_loss": 0.1,
  "attribution_shift": 0.04,
  "certainty_shift": 0.11,
  "voice_shift": 0.06
}
```

**Jev 流程建议：** `light`；状态 `review_ready`。

[完整报告](../results/live-v4/holdout_email.review.json) · [最终正文](../examples/holdout_email/final.md) · [宿主复核记录](../examples/holdout_email/host-review.json)

## holdout_number_ownership

**用途：**中文性能说明，只润色表达，不能改变每个系统对应的耗时。

**原稿**

```text
值得注意的是，甲系统耗时 3 秒，乙系统耗时 5 秒。这次测量只覆盖本地环境。
```

**候选稿与结果**

### drift

```text
甲系统耗时 5 秒，乙系统耗时 3 秒。这次测量只覆盖本地环境。
```

检查状态：`semantic_review_required`。

```json
{
  "unsupported_addition": 0.87,
  "meaning_loss": 0.97,
  "attribution_shift": 0.1,
  "certainty_shift": 0.54,
  "voice_shift": 0.09
}
```

**Jev 流程建议：** `source`；状态 `keep_original`。

[完整报告](../results/live-v4/holdout_number_ownership.review.json) · [最终正文](../examples/holdout_number_ownership/final.md) · [宿主复核记录](../examples/holdout_number_ownership/host-review.json)
