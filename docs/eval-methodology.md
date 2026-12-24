# Evaluation Methodology

Blobfish Legal Estate evaluates legal agents across **50 Public Benchmark tasks** (one per doctrinal category across 8 legal practice domains, plus 3 paired counterfactual `view_b` packets = **53 active public packets**) and **950 Sealed Private Held-Out tasks** (**1,003 total packets**). The solver sees only the selected evidence packet and its public Schema `2.0.0` contract.

## Required Deliverables

Every task requires two synchronized files:
1. **Named Word Memorandum (`<deliverable>.docx`)** — Must contain standalone `Analysis` and `Schedule` headings, at least 150 substantive words with 40+ distinct tokens, genuine non-filler prose outside tables, and a populated Word table recording each `memo_fields` path in the first cell and its verdict value alone in the last cell.
2. **Typed Structured Verdict (`verdict.json`, Schema `2.0.0`)** — Contains `task_id`, `schema_version`, `overall_status`, `findings` (every nested check declared in the active contract), and `citations`. Numbers are compared against declared absolute tolerances, dates normalize to ISO calendar dates, and set checks are order-invariant.

## Pinpoint Locator Grammar (7 Evidence Types)

Every required `claim_key` in `citation_rule.required_claim_keys` must be supported by a verbatim quote verified at a decisive locator in an active evidence file:

| Evidence Modality | Locator Format |
|---|---|
| **PDF** | `page:6` (1-based physical page including covers) |
| **Word (`.docx`)** | `paragraph:8`, `table:T:row:R`, `comment:N`, or `revisions` (native OOXML track changes) |
| **Spreadsheet (`.xlsx`)** | `sheet:Cash Summary!B23` or bounded range `sheet:Cash Summary!B23:C25` (max 25 cells, preserving formula + cached value) |
| **Structured ESI (`.csv`)** | `row:N` (1-based, header is `row:1`) |
| **Transcript (`.txt`)** | `time:00:00` or `line:1` |
| **Email (`.eml`)** | `header:Subject` or message body span |
| **Presentation / Embedded** | `slide:N`, `slide:N:table:T:row:R`, `attachment:filename.docx#revisions`, or `attachment:filename.pdf#page:6` |

Prose quotes require at least five literal words; single spreadsheet cells require full displayed content (including formula and cached value); full headers, revision counts, email addresses, ISO timestamps, and statutory citations are accepted directly. Any fabricated file path or fabricated quotation fails grounding immediately; invalid non-fabricated citations fail individually and invalidate grounding above a 25% error rate.

## Evaluation Modes & Metrics

### 1. Offline Deterministic & Grounding Gate (`offline_deterministic_only`)
Used in Harbor containers, CI verification, and closed-book sweeps. Binary `all_pass` (`reward = 1`) requires **all three** gates simultaneously:
- **100% deterministic findings exact** (`deterministic_score == 1.0`),
- **100% verbatim pinpoint citation grounding** (`grounding_score == 1.0`), and
- **Word memorandum structure and schedule agreement** (`work_product_structural_ok == True`, matching every `memo_fields` entry against the submitted verdict without conflicting rows or blanket rejections).

### 2. Multi-Trial Reliability Metrics (`k = 8`)
To measure both capability and end-to-end reliability (matching the APEX-Accounting reporting standard), frontier sweeps run `k = 8` independent closed-book trials per task:
- **Mean Score:** Average weighted deterministic criteria score across all trials and tasks.
- **Pass@1 (All-Pass):** Fraction of individual trials achieving `all_pass == True`.
- **Pass@8:** Unbiased probability of achieving at least one `all_pass` within 8 independent attempts.
- **Pass^8:** Probability that **all 8** independent attempts pass end-to-end (`all_pass == True` on 8/8 trials).

### 3. Dual Evidence-Grounded Judge Mode (`dual_judge`)
After passing the deterministic prerequisite gate, `dual_judge` sends two distinct configured LLM judges (`--judge-a`, `--judge-b`) the counsel assignment, verified evidence excerpts, submitted Word paragraphs and tables, and one rubric criterion at a time. Only criteria approved by **both** judges earn credit; missing credentials or malformed votes never award credit.

## Verifier Controls & Anti-Exploit Suite

Every task ships with **5 negative controls** (`mut_01`, `mut_02`, `mut_03` single-field substantive mutations with intact citations, `ctrl_bad_memo`, and `ctrl_junk_citations`) plus full-length contradicting memos, empty/NOP submissions, paraphrase invariance checks, and bidirectional counterfactual View A ↔ View B flip proofs (`L-02-01`, `L-07-01`, `L-28-01`).

Across the full 1,000-task estate, **`9,015 / 9,015` verifier controls pass** (`1,003/1,003` offline-oracle, `1,003/1,003` NOP rejected, `5,000/5,000` mutants rejected, `1,003/1,003` anti-exploit attacks rejected, `1,003/1,003` paraphrases passing, and `3/3` bidirectional counterfactuals verified).

## Operator Reference

```bash
# Local offline self-test
python -m lab_core.harness.run --task L-02-01 --model offline-oracle
python -m lab_core.evaluation.run_eval --latest --offline

# Live frontier run (openai/<m>, anthropic/<m>, google/<m>, xai/<m>)
python -m lab_core.harness.run --task L-02-01 --model google/gemini-4-neon-xhigh
python -m lab_core.evaluation.run_eval --latest --offline

# Harbor container export
python -m lab_core.sandbox.harbor_export --task L-02-01 --dest /tmp/harbor-L-02-01 --overwrite
```
