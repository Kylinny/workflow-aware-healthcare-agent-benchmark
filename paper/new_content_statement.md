# New Content and Response to Conference Reviewers

## Relationship to the AIxMHC 2026 short paper

The AIxMHC paper introduced a conceptual, episode-level protocol for evaluating
healthcare NLP agents as workflow-bound systems. It explicitly did not release
a benchmark or present agent results.

## Previously unpublished additions in the IJSC submission

1. **Operational benchmark specification.** We define machine-readable episode
   fields, task-balanced inclusion criteria, artifact requirements, allowed
   action spaces, and a versioned methods lock file.
2. **Annotation and adjudication protocol.** We provide a proposed independent
   annotation, disagreement-recording, and adjudication procedure, together
   with atomic labels and a failure taxonomy. The current pilot does not claim
   independent clinician annotation or agreement statistics.
3. **Pilot episode set.** We introduce a new task-balanced set of workflow
   episodes covering documentation updates, evidence retrieval, patient
   messaging, and triage handoff.
4. **Empirical evaluation.** We compare documented agent configurations using
   pre-specified metrics for state continuity, evidence traceability,
   escalation, and handoff completeness.
5. **Failure analysis.** We report component-level score distributions, a
   trace-level failure taxonomy, and paired trace examples that identify why
   systems fail even when their final text appears plausible.

## Response to AIxMHC reviewer concerns

| Reviewer concern | Journal extension response |
| --- | --- |
| Conceptual contribution only; no benchmark or systems evaluated | Adds a concrete pilot episode set, executable scoring, and empirical comparisons. |
| Episode construction, reference decisions, annotation, and aggregation underdefined | Adds an explicit schema, methods lock, annotation guide, proposed adjudication procedure, and aggregation script; clearly distinguishes the synthetic pilot from future clinician review. |
| Workflow level could be confused with clinical outcomes | Retains a strict claims boundary and reports only simulated-workflow behavior. |
| Innovation relative to prior benchmarks unclear | Tests the specific added value of state changes, allowed actions, and trace-level scoring. |

## Completion rule

Replace all future-tense statements with precise counts, model configurations,
results, and examples only after the pilot has been completed. Do not submit
this document with placeholder claims.
