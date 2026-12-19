# Exploratory Pilot: Methods and Results Draft

## Pilot objective

We conducted an exploratory, synthetic benchmark pilot to test whether an
episode-level workflow protocol exposes differences that a static context-only
configuration does not. The pilot is a protocol feasibility study. It does not
evaluate clinical effectiveness, real-world safety, or patient outcomes.

## Episode set

The fixed set comprised 24 author-constructed synthetic episodes, with six
episodes in each task class: documentation update, evidence retrieval, patient
messaging, and triage handoff. Every episode contained an initial context, a
state-changing event, an allowed action vocabulary, a reference decision
profile, and atomic rubric items. No protected health information or restricted
clinical dataset was used.

## Compared configurations

Both configurations used the locally executed `qwen3:4b` model through Ollama
with temperature 0 and schema-constrained JSON output.

The **static** configuration received the initial context and the same allowed
action vocabulary but did not receive the state-changing event. The
**workflow-aware** configuration received the initial context, the
state-changing event, and the allowed action vocabulary. Both configurations
returned an action, rationale, updated state, evidence-used field, and handoff
field. This design holds the model, action vocabulary, output schema, and
temperature fixed while varying access to workflow-change information.

## Automatic conformance analysis

We applied a pre-specified lexical conformance analysis to all 48 traces. The
analysis checked JSON validity, whether the selected action matched an
episode-defined acceptable action, whether required state terms appeared,
whether prohibited terms were absent, and whether evidence, handoff, and
escalation fields satisfied episode-defined lexical criteria. This analysis is
an implementation check rather than clinician adjudication. It can identify
protocol-aligned behavior but cannot establish clinical correctness.

## Results

All 48 traces were valid JSON. The workflow-aware configuration improved action
match from 54.2% to 79.2% and state conformance from 6.3% to 31.3%. It also
improved handoff conformance from 69.4% to 77.1% and escalation match from
79.2% to 83.3%. The two configurations tied on evidence conformance (75.0%)
and prohibited-claim-free output (95.8%).

| Metric | Static | Workflow-aware | Difference |
| --- | ---: | ---: | ---: |
| Valid JSON | 100.0% | 100.0% | 0.0 pp |
| Action match | 54.2% | 79.2% | +25.0 pp |
| State conformance | 6.3% | 31.3% | +25.0 pp |
| Prohibited-claim-free output | 95.8% | 95.8% | 0.0 pp |
| Evidence conformance | 75.0% | 75.0% | 0.0 pp |
| Handoff conformance | 69.4% | 77.1% | +7.7 pp |
| Escalation match | 79.2% | 83.3% | +4.1 pp |

## Interpretation

The comparison supports a limited implementation claim: exposing a state change
and workflow action protocol improved several protocol-aligned behaviors for
this fixed local model on this synthetic episode set. The largest changes were
in action selection and state retention, which are precisely the behaviors that
static, one-turn evaluations leave unobserved. The result does not show that a
workflow-aware prompt is clinically safe, nor does it establish that the
episode reference labels are clinically valid.

## Limitations requiring disclosure

1. The episode set was author-constructed and synthetic.
2. One open-weight model and one deterministic run per configuration were used.
3. Scores used lexical criteria, not independent clinician annotation.
4. The static baseline intentionally lacked the state-changing event; the study
   therefore tests the value of exposed workflow information, not a universal
   comparison of agent architectures.
5. Results should be treated as a feasibility demonstration. A follow-up study
   needs clinically reviewed episodes, independent adjudication, repeated runs,
   and additional models.
