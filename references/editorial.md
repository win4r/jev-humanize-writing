# Editing criteria

Use these as contextual judgments, not a word blacklist. Preserve the user's chosen genre and voice. A regulatory note, research summary, product description, essay and personal email should not all sound alike.

| Problem | Edit | Preserve |
| --- | --- | --- |
| An opening announces the importance of a topic before stating anything | Start with the concrete point already present | Genuine author framing or a thesis with substantive meaning |
| Grandiose adjectives obscure an observed result | State the observed result directly | Explicit author opinion, attributed evaluation and evidence limits |
| Several sentences repeat one proposition | Merge only the repeated meaning | Distinct examples, conditions and conclusions |
| Repeated stock transitions substitute for a logical connection | Make the connection through meaning and sentence order | Real contrast, causality, conditions and uncertainty |
| Assistant service phrases intrude into an article | Remove the service framing | The same words inside actual quotes or dialogue |
| Sentence structure is uniformly mechanical | Adjust clauses and paragraph breaks to follow the argument | Purposeful lists, technical precision and the author's rhythm |

Do not add colloquialisms, deliberate mistakes, fabricated personal stories, fake research, stronger causal claims or unsupported specificity. Avoid “synonym spinning”: keep technical terms stable. A short or formal original can already be natural. This workflow does not determine who wrote a text and makes no promise about third-party detectors.

## Example: limited experiment

Original:

> 值得注意的是，在本次 20 份文档的测试中，处理耗时从 10 分钟降至 8 分钟，充分彰显了该工具的巨大潜力。不过，这可能与缓存有关，尚未经过重复验证。

Possible revision:

> 本次测试处理了 20 份文档，耗时从 10 分钟降至 8 分钟。这可能与缓存有关，尚未经过重复验证。

The change removes editorial inflation while retaining the original observed quantities and limitation. Do not change it to “提高效率 20%” or “我用了一个月后发现它很可靠”: those add a calculation or a personal experience the source did not contain.

## Example: attribution

Original: “作者称这个方法可能减少等待，但尚未独立验证。”

Keep attribution, possibility and verification status. “这个方法减少等待” loses all three, even without changing any number. This is why lexical checks alone are insufficient.

## Example: formal writing

“本研究仅分析公开数据。样本来自同一地区，结论不适用于其他人群。” is direct and appropriately formal. Leave it alone unless the user asks for a different genre. Do not manufacture a chatty introduction.

## Host review record

A review note may identify the reviewer as `host-agent`, list concrete changes, and state whether facts, attribution, uncertainty, stance and coverage were retained. Bind the note to the exact source/candidate SHA-256 values in the report. If prose changes afterward, compare and review again. Do not claim that the script has independently verified this human/agent judgment.
