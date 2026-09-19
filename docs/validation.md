# Validation / 验证说明

Version **0.1.0**. Live evaluation date: **2026-09-19**.

## Reproducible offline checks

```bash
python3 -I -B -m unittest discover -s tests -v
```

The 34 regression tests use temporary synthetic files and a fake API client. They cover preservation checks, local-only behavior, source retention, ambiguous-risk review, acceptable alternatives sharing preference, incomplete API results, credential refusal, file boundaries, import isolation, private exclusive reports, and typed response validation.

34 项离线测试可直接复现，不需要 API Key。它们验证代码行为，不验证 Jev 对任意文章的判断准确率。独立代理评审未完成；这些不是外部机构审计结果。

## Live evaluation provenance

All cases were written for development. The [first eight cases](../examples/cases.json) informed rubric iteration. Three [additional cases](../examples/holdout.json) were introduced later, then reused for the final run. Their historical filenames contain `holdout`, but they are **not a pristine held-out benchmark**.

所有样例均为合成文本。`holdout` 是历史文件名，三个补充样例也在最终轮复用，不能把它们称为完全独立的盲测集。

Jev model: `jev-1.13.0`. Endpoint: `https://api.typesafe.ai/v1/systemone`.

| Round | HTTP attempts | Input tokens | Output tokens |
| --- | ---: | ---: | ---: |
| Initial rubric | 14 | 21,679 | 2,203 |
| More explicit criteria | 14 | 26,467 | 2,203 |
| Focused fidelity check | 25 | 39,127 | 3,251 |
| Final selection policy | 24 | 38,281 | 3,140 |
| Total | 77 | 125,554 | 10,797 |

All attempts succeeded. These are measured development totals, not pricing estimates or per-document costs. See [aggregate record](../results/validation-summary.json) and [final-round summary](../results/live-v4/summary.json).

The initial policy rejected every revision, including reasonable ones. Narrower criteria and a focused fidelity check improved usefulness. Equivalent surface edits were merged into one answer option to avoid splitting probability across acceptable outcomes. Final selection separates whether a revision is acceptable from which acceptable revision is preferred.

The final round recommended revisions in five cases, retained the source or rejected problematic edits in three cases, and conservatively held reasonable edits in three cases. All eight intentionally problematic candidates were excluded. This small development set does not establish general precision, recall, factual correctness, or authorship detection.

首轮所有改稿都被拦下；修订标准后提高了可用性，但仍有三组保守拦截，其中既有“删除评价是否改变作者立场”的争议，也有无害删词被误报的情况。初筛与复核来自同一模型，不能当作独立验证。请保留人工/宿主复核。

## Published evidence

- [Chinese case walkthrough](examples.zh-CN.md), including source text, candidates, and risk responses.
- [Example files](../examples/): sources, candidates, selected final texts, and host review records.
- [Final reports](../results/live-v4/): questions, validated answers, hashes, status, usage, and failures.
- [Aggregate usage](../results/validation-summary.json) for all four rounds.

Only final-round detailed reports are included in this public repository. The first three rounds are represented by their historical aggregates. Reports contain validated API answers, not raw HTTP transcripts. No API credential is included.

Host review files identify `host-agent` as the reviewer. They bind the final prose to source/final hashes and record a source-fidelity review; they are not independent external fact checks or user approval. Published `final.md` files follow the recorded workflow recommendations, so a held candidate can result in an unchanged source.

每个最终稿都绑定原稿和最终文本哈希。`host-agent` 的复核不等于独立事实核验；被保守拦下时，公开的 `final.md` 可能仍是原稿。

## Reevaluate with your own key

```bash
python3 -I -B tools/evaluate_examples.py \
  --out /absolute/new-evaluation-directory --prompt-key
```

The output directory must not exist. Without `--prompt-key`, the runner reads `TYPESAFE_API_KEY`. It uses the current implementation and a maximum of 32 HTTP attempts by default. It never generates revisions, modifies sample texts, or overwrites published results. API errors or budget exhaustion produce incomplete evidence; inspect reports and the summary. Live calls are excluded from CI.

Reproduction means repeating the procedure, not obtaining identical model responses. Model availability and outputs may change. No price or production-accuracy claim is inferred from these examples.
