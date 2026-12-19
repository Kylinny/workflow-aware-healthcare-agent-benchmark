# IJSC Submission Source Package

This package supports the revised journal manuscript, *Toward Workflow-Aware
Benchmarking for Healthcare NLP Agents*.

## Paper Sources

- `paper/ijsc_manuscript.tex`: revised manuscript.
- `paper/ijsc_references.bib`: bibliography database.
- `paper/ws-ijsc.cls` and `paper/ws-ijsc.bst`: IJSC template dependencies.
- `paper/ijsc_extension_statement.tex`: separately requested statement
  describing newly added material and responses to conference reviews.

Compile the manuscript from `paper/` with `latexmk -pdf ijsc_manuscript.tex`.
Compile the separate extension statement with
`latexmk -pdf ijsc_extension_statement.tex`.

## Reproducibility Materials

- `protocol/`: fixed schema, episode catalogue, and locked methods record.
- `annotation/`: proposed annotation and adjudication guide.
- `data/episodes/`: 24 author-constructed synthetic episodes.
- `data/runs/`: retained prompts, responses, and manifests for the reported
  Qwen3-4B and Qwen3-1.7B executions.
- `results/`: automatic lexical-conformance summaries and trace-level scores.
- `scripts/`: episode generation, local Ollama execution, and scoring scripts.

The study evaluates synthetic episodes only. The package contains no protected
health information, restricted clinical data, or patient-generated content.
The automatic scores are not clinician adjudication and should not be
interpreted as clinical validation.

## License

The Python scripts are available under the [MIT License](LICENSE). Manuscript
sources, documentation, synthetic episodes, protocol records, model traces,
and results are available under [CC BY 4.0](LICENSE-DATA.md).
