# IJSC Submission Source Package

This package supports the revised journal manuscript, *Toward Workflow-Aware
Benchmarking for Healthcare NLP Agents*.

## Authors

Junyi Yao (Washington University in St. Louis), Baichuan Li (Southern Methodist
University), Zihao Zheng (Washington University in St. Louis), and Jiayu Long
(Washington University in St. Louis).

## Installable version

The episodes, prompts, scorer, and model traces are also maintained as the
**workflow track** of
[healthcare-escalation-bench](https://github.com/Garyouki/healthcare-escalation-bench),
the companion benchmark by the same authors. There it installs with `pip`,
runs against Ollama or any OpenAI-compatible API, and its tests rescore the
traces in this package against the published results. The workflow track
ships with healthcare-escalation-bench 0.2.0; until that release is on PyPI,
install from GitHub:

```bash
python -m pip install "git+https://github.com/Garyouki/healthcare-escalation-bench"
escalation-bench workflow info
escalation-bench workflow run --model qwen3:4b --out traces.jsonl
escalation-bench workflow score traces.jsonl
```

This repository keeps the manuscript sources and the original release as
submitted.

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

## Citation

```bibtex
@unpublished{yao2026workflowaware,
  title  = {Toward Workflow-Aware Benchmarking for Healthcare NLP Agents},
  author = {Junyi Yao and Baichuan Li and Zihao Zheng and Jiayu Long},
  year   = {2026},
  note   = {Manuscript under review}
}
```

GitHub's "Cite this repository" button reads `CITATION.cff`.

## License

The Python scripts are available under the [MIT License](LICENSE). Manuscript
sources, documentation, synthetic episodes, protocol records, model traces,
and results are available under [CC BY 4.0](LICENSE-DATA.md).
