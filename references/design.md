# Design and limits

## Feasibility

Jev returns typed decisions rather than generated prose. This skill is a hybrid: the host writing agent creates candidates; Python preserves the workflow and lexical anchors; Jev diagnoses style and evaluates source/revision fidelity. It is not a standalone Jev text generator or an authorship detector.

The official TypeSafe skill informed atomic questions, aligned state/candidates, no-match options and probability interpretation. The existing local editorial workflow informed preservation of facts, attribution and author voice. This skill is self-contained and does not require either other skill at runtime.

## Judgments

Diagnosis asks four independent Noul questions about padding, repetition, grandiose scaffolding and inappropriate assistant phrasing; a Score about directness; and a Choice selecting an actual paragraph or none. Reported paragraphs have deterministic source line numbers. Phrase matching is advisory and will also match harmless quotations.

Comparison asks five independent Noul questions: unsupported addition, loss/change of substantive meaning, changed attribution, changed certainty/scope, and changed author voice. It also obtains the same directness Score for original and revision, plus a source/revision/tie preference. No model-generated rationale is invented; the predefined question states what was assessed.

A candidate is eligible for host review when preference selects revision with confidence >= 0.6 and semantic checks pass. All five risk probabilities <= 0.15 pass the first gate. If the maximum risk is between 0.15 and 0.65 (exclusive), a second request classifies the actual change as preserved, substantive_change or unclear; only preserved with confidence >= 0.8 passes. Equivalent phrasing and removal of non-substantive filler share one option so acceptable outcomes do not compete. A risk >= 0.65 is never overridden automatically. The second request sees both full texts but not the first scores or a suggested answer. It uses the same model, so it is not independent verification. All initial warnings remain in the report. Scores are recorded for inspection, not combined into an “AI score” or used as an optimization target. Identical candidates keep the source without a call. Protected-content changes are rejected before calling Jev. For multiple eligible candidates, a final Choice includes their full text plus the original. Selection requires that the chosen item is eligible and total probability assigned to eligible drafts is >= 0.8. Competition between two previously qualified drafts can lower ranking confidence without invalidating both; report that uncertainty. Selecting source, insufficient eligible probability mass, or any API failure retains the source. Defaults are engineering heuristics, not measured accuracy.

## Deterministic guards

Preserve exact detected headings (ATX and basic setext), fenced code, basic indented code lines, blockquotes, pipe-containing lines, YAML front matter, inline code, common paired quotes, Markdown links, bare HTTP(S) URLs, Arabic numeric tokens and common number-unit pairs. Headings/blocks keep order; other tokens keep multiplicity. Optional protected terms keep exact occurrence counts.

This is a conservative lexical guard, not a full Markdown parser or a meaning proof. It may block valid stylistic changes or miss nested syntax, some quotes, Chinese written numerals, entity substitutions and unit ownership. For example, swapping which company owns an unchanged number requires semantic review. Preserve all tables, math, HTML and uncommon structures manually; do not describe them as fully parser-verified. The style workflow does not silently waive a guard.

## Transfer, credentials and files

Local mode makes no network calls. Jev mode transmits the actual source/revision and brief to `https://api.typesafe.ai/v1/systemone`; diagnosis also includes paragraph text. There is no general anonymization. Common credential patterns cause refusal rather than automatic redaction that changes editing evidence; unknown secrets can still be missed. Analyze only the selected authorized manuscript.

Python 3.10+, standard library. Use -I -B to isolate imports from the target working directory and avoid bytecode writes. Inputs are bounded UTF-8 regular files, final-component symlinks and special files are refused where OS facilities permit. This is not a filesystem sandbox. Each input is limited to 12000 characters and 100000 bytes; each serialized state to 28000 characters. At most three revision candidates, a 2000-character brief, and 8 HTTP attempts by default (configurable up to 32). No silent truncation, automatic continuation, or model fallback.

The client refuses redirects, uses a 45-second timeout, retries 429/5xx once after two seconds within budget, and validates finite Noul/Choice/Score answers including candidate sets and score distributions. Authentication/redirect failures disable later calls. System proxy settings may apply. API failures can still have unreported billing; an HTTP-attempt cap is not a token cap.

Source/revision files remain unchanged. New JSON reports use 0600 and refuse overwrite, including output symlinks. Reports contain hashes, local matched phrases, questions, validated answers, token usage and failures. Reports can contain manuscript fragments and should be treated as private. CLI summaries contain no API keys or manuscript body.

## CLI and exit codes

```
editor.py diagnose SOURCE --mode local|jev --json-out NEW_REPORT
editor.py compare SOURCE --candidate ID=PATH [--candidate ID=PATH] --mode local|jev --json-out NEW_REPORT
```

`--brief` defines editorial audience/genre; `--protect` loads an array of exact terms; `--prompt-key` reads a hidden key or omit it for TYPESAFE_API_KEY. `--model` defaults to jev-1.13.0.

- 0: requested review procedure completed, including a local-only report or keep-original outcome; not automatic acceptance.
- 1: every supplied candidate failed a protected-content check.
- 2: input, configuration or output setup error.
- 3: incomplete Jev analysis. No revised candidate recommended.

Inspect status, candidate judgments, errors and mode rather than relying on the exit code alone. `host_review_required` remains true. Fact-checking against external sources is not performed.

## Primary references

Checked 2026-09-19:

- https://docs.typesafe.ai/concepts/system-one — typed decisions, not generation.
- https://docs.typesafe.ai/api — HTTP request/response contract.
- https://docs.typesafe.ai/primitives/score — ordered descriptive levels, distribution and confidence.
- https://docs.typesafe.ai/cookbooks/citation_check — literal checks followed by contextual judgment, with uncertainty retained.

The HTTP helper was adapted from the previously developed jev-security-scan client, adding Score validation. No third-party code is run to edit manuscripts.
