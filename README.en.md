# Jev Humanize Writing

[中文](README.md) | **English**

Make prose more natural while preserving facts, attribution, caveats, and author voice. Intended for light editing of Chinese and English technical articles, product descriptions, personal notes, and work emails.

This project combines an **agent writing skill and a Python review tool**: your host agent writes revisions, TypeSafe Jev diagnoses and compares them, code protects lexical anchors, and the host reviews the final prose.

> Jev returns structured judgments, not generated prose. The CLI does not write articles or detect AI authorship. Jev mode sends actual manuscripts and revisions to TypeSafe; offline mode is available for private material. No third-party AI-detector bypass is promised.

## Why this design

Here, naturalization targets observable editorial problems: empty introductions, repeated meaning, vague embellishment, inappropriate chatbot phrasing, and mechanical transitions. It does not mean making every genre conversational or inventing experiences to sound authentic.

[Jev](https://docs.typesafe.ai/concepts/system-one) provides typed Noul, Score, and Choice judgments. It can assess lost caveats or compare clarity, while your existing Codex / Claude Code host writes the revision. No additional text-generation API is required.

```mermaid
flowchart LR
    A[Preserve source] --> B[Host agent writes revision]
    B --> C[Check protected content]
    C --> D[Jev comparison and fidelity review]
    D --> E[Host checks complete text]
    E --> F[Deliver prose and separate report]
```

An already suitable original may remain unchanged. Style editing does not silently summarize, rewrite titles, correct facts, or add calculations. Those changes require an explicit editorial task and a new baseline.

## Use cases

| Context | Editorial focus |
| --- | --- |
| Technical explainers and research reporting | Remove scaffolding while retaining attribution, possibility, and verification limits |
| Product descriptions and articles | State features, uses, and limitations directly |
| Personal notes and opinion pieces | Preserve perspective and opinions; do not invent experiences or conversations |
| English emails and work notes | Remove unnecessary framing while retaining recipients, deadlines, and commitments |
| Formal research prose | Keep appropriate formality; avoid editing for its own sake |
| Markdown with code and citations | Protect code, quotations, and links before editing surrounding prose |

## Requirements

- **Python 3.10+**, standard library only. No `pip install` required.
- Local mode needs no API key and makes no network requests.
- Jev mode needs a [TypeSafe](https://typesafe.ai/) API key; usage may incur charges.
- The writing workflow needs a host agent capable of reading/writing files and running Python. The standalone CLI only diagnoses and compares existing text.
- Primarily intended for macOS / Linux. POSIX permissions and symlink behavior are tested; Windows has not been fully validated.

## Installation

Clone and inspect the source:

```bash
git clone https://github.com/win4r/jev-humanize-writing.git
cd jev-humanize-writing
```

The standalone CLI is ready to use. For an agent installation, run **one** of the following from the repository root. An existing destination prevents copying, so an installed skill is not overwritten.

**Codex:**

```bash
skill_dir="$HOME/.codex/skills/jev-humanize-writing"
mkdir -p "$(dirname "$skill_dir")"
if mkdir "$skill_dir"; then
  cp -R SKILL.md scripts references agents "$skill_dir/"
fi
```

**Claude Code:**

```bash
skill_dir="$HOME/.claude/skills/jev-humanize-writing"
mkdir -p "$(dirname "$skill_dir")"
if mkdir "$skill_dir"; then
  cp -R SKILL.md scripts references agents "$skill_dir/"
fi
```

Start a new agent session to load the skill; discovery behavior depends on the client version. No background hooks are installed. See [SKILL.md](SKILL.md) for the workflow.

## Using it with an agent

Codex:

```text
Use $jev-humanize-writing to lightly edit /absolute/path/article.md with Jev review.
Write for technical readers, removing filler and mechanical phrasing.
Keep facts, attribution, caveats and author voice. Deliver one clean revision and a separate review record.
```

Claude Code:

```text
Use the jev-humanize-writing skill to lightly edit /absolute/path/article.md with Jev review.
Keep its facts, attribution, caveats and author voice.
Deliver one clean revision and a separate review record.
```

Offline request:

```text
Use the jev-humanize-writing skill to edit this draft offline.
Do not send its contents to external services.
```

The host can still revise the text, and the script provides local leads and mechanical checks, but it must state that **Jev did not run**. Light editing is the default. Preserve the source genre unless another audience or style is requested. Specify substantive rewriting, summarization, or fact correction explicitly.

## API keys and privacy

Jev mode sends the **actual source, revisions, and editorial brief** to `https://api.typesafe.ai/v1/systemone`. It does not provide general anonymization. An explicit request to use Jev on a named manuscript authorizes that scope; use local mode for offline requests or private material outside that authorization.

Supply a key through `TYPESAFE_API_KEY`, or use `--prompt-key` for hidden terminal input. Never put a real key in source, command-line arguments, manuscripts, or reports. The tool does not persist keys.

Detected common credential patterns block remote review. Prepare an explicitly sanitized copy first. This check cannot detect every secret; silent redaction could alter editorial evidence, so the tool does not automatically rewrite sensitive text and continue.

## CLI quick start

Run from the cloned repository. Replace placeholder paths with your files. **Have the host agent write a candidate first**; the CLI reviews it rather than generating it.

### Local diagnosis

```bash
report_dir="$(mktemp -d)"
python3 -I -B "$PWD/scripts/editor.py" diagnose /absolute/source.md \
  --mode local --json-out "$report_dir/diagnosis.json"
```

### Compare a revision with Jev

```bash
report_dir="$(mktemp -d)"
python3 -I -B "$PWD/scripts/editor.py" compare /absolute/source.md \
  --candidate light=/absolute/source.humanized.md \
  --brief 'A concise technical note. Keep all facts, attribution and caveats; do not summarize.' \
  --mode jev --prompt-key --json-out "$report_dir/review.json"
```

Omit `--prompt-key` if the environment variable is already set. For an installed skill, use the script's absolute path in its skill directory.

Keep **`-I -B`**: isolated imports prevent working-directory or `PYTHONPATH` modules from shadowing trusted helpers; bytecode writes are suppressed. Sources and revisions remain unchanged. Reports must be new files, created with `0600` permissions; existing files and output symlinks are refused.

### Multiple candidates and protected terms

Supply up to 3 `--candidate ID=PATH` arguments. IDs must be unique lowercase identifiers starting with a letter, containing only lowercase letters, digits, or underscores, and cannot be `source`.

```bash
python3 -I -B "$PWD/scripts/editor.py" compare /absolute/source.md \
  --candidate light=/absolute/light.md \
  --candidate alternative=/absolute/alternative.md \
  --protect /absolute/terms.json \
  --mode jev --prompt-key --json-out /absolute/new-review.json
```

`terms.json` is an array of strings, such as `["ProjectName", "Research Team"]`. Each term must occur in the source; revisions must preserve its exact occurrence count. Candidates are checked individually before selecting among qualified revisions and the original.

## Example and real response

**Source:**

> It is worth noting that the draft is ready for review. Please leave comments by Friday; we have not agreed on a publication date.

**Recommended revision:**

> The draft is ready for review. Please leave comments by Friday; we have not agreed on a publication date.

The deadline and lack of a publication commitment remain. Fields excerpted from the final-round report:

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

This recommends host review, not factual or quality certification. See the [full report](results/live-v4/holdout_email.review.json), [11 examples with responses (Chinese commentary)](docs/examples.zh-CN.md), and [source, candidate, and final files](examples/). All specimens are synthetic; some candidates intentionally contain errors.

## Observed results and limitations

Four development rounds on 2026-09-19 used `jev-1.13.0`: **77 real HTTP requests**, with reported usage of **125,554 input / 10,797 output tokens**. These are development totals, not per-article costs.

The final round contained 11 cases and 24 requests:

| Outcome | Cases | Examples |
| --- | ---: | --- |
| Revision recommended for host review | 5 | Attribution, personal voice, product copy, conditions, English email |
| Original retained or problematic revision rejected | 3 | Already suitable formal prose, lost negation, swapped numeric ownership |
| Reasonable edits still held conservatively | 3 | Removing evaluations in Chinese/English descriptions, and one Markdown filler deletion |

None of the 8 predefined problematic candidates was recommended. However, the small sample informed development and **does not establish general accuracy, reliable unattended editing, or detector bypass**. Removing grandiose language can also change an author's opinion, and harmless edits can trigger false positives.

This repository publishes final-round reports and aggregate usage from earlier rounds, not all earlier reports. Multiple passes use the same model and are not independent verification. An independent agent review was not completed. See [validation notes](docs/validation.md).

## Options, statuses, and exit codes

| Option | Default / limit |
| --- | --- |
| `--mode` | `local` or `jev`; defaults to `local` |
| `--model` | `jev-1.13.0`; no automatic fallback |
| `--brief` | Audience, genre, and editing constraints; up to 2,000 characters |
| `--candidate` | Comparison requires 1–3 candidates; diagnosis accepts none |
| `--protect` | Optional JSON array of protected terms |
| `--max-calls` | 8 HTTP attempts including retries; configurable from 1 to 32 |
| `--json-out` | Required path to a new report file |

Each input is limited to 12,000 characters / 100,000 bytes; serialized state is limited to 28,000 characters. Split long manuscripts at complete sections and review the whole document afterward. Nothing is silently truncated. An attempt budget is not a token budget. The client uses a 45-second timeout, retries 429/5xx once after two seconds, and refuses redirects.

| Status | Meaning |
| --- | --- |
| `diagnosed` | Jev diagnosis completed; no revision generated |
| `review_ready` | Candidate awaits host review |
| `keep_original` | Workflow recommends retaining the source |
| `local_only` | Local checks only; Jev did not run |
| `incomplete` | Remote analysis failed or is incomplete; source retained |

Exit codes: `0` = procedure completed, including local-only or keep-original outcomes; `1` = every candidate failed mechanical protection; `2` = input/setup/output error; `3` = incomplete Jev analysis. Exit 0 is not approval; inspect statuses and candidate judgments.

Noul expresses yes-probability, Score places text on a specific rubric, and Choice/Score confidence describes distribution concentration. None guarantees correctness. Protection rules are not a full Markdown parser: entities, written-out numbers, nested syntax, and the ownership of unchanged numbers can be missed. Source claims are not automatically verified against external evidence. See [design notes](references/design.md) for thresholds.

## Tests and reproduction

Offline tests require no credentials:

```bash
python3 -I -B -m unittest discover -s tests -v
```

The 34 regressions cover protected content, read-only files and import isolation, credential refusal, candidate selection, malformed responses, and API failures. GitHub Actions runs offline tests only.

Optionally reevaluate the 11 cases with your own key; this calls TypeSafe and consumes API usage:

```bash
python3 -I -B tools/evaluate_examples.py \
  --out /absolute/new-evaluation-directory --prompt-key
```

The output directory must not exist. Published records are never overwritten. The default budget is 32 HTTP attempts, and responses may differ from historical results. The runner evaluates supplied candidates; it neither generates new ones nor treats author-defined expectations as a general benchmark.

## Layout and license

```text
SKILL.md                  Agent workflow
agents/openai.yaml        Codex display metadata
scripts/editor.py         Diagnosis, protection, comparison, CLI
scripts/jev_client.py     TypeSafe client and response validation
references/              Editorial criteria and operating limits
tests/                   Offline regressions
tools/evaluate_examples.py Optional live reevaluation
examples/                Synthetic sources, revisions, finals, host records
results/                 Final-round reports and development usage
docs/                    Examples and validation notes
```

The official [TypeSafe skill](https://github.com/typesafe-ai/skills) informed the typed judgment design. The HTTP helper was adapted from [jev-security-scan](https://github.com/win4r/jev-security-scan), adding Score validation. No other skill or third-party Python package is required at runtime.

[MIT License](LICENSE). This is a community tool, not an official TypeSafe endorsement.
