# Evaluation

`dataset.json` includes answerable, unanswerable, and prompt-injection cases. `run_eval.py` provides metric aggregation helpers and explicitly prints no metrics because it does not execute retrieval or generation.

For a provider-backed run, record per-example retrieved source IDs, reference match judgments, citation validity, correctness, abstention, latency, and injection outcome. The dataset is intentionally small and is a debugging aid, not a reliability guarantee. Definitions: Hit@K is whether a relevant source appears in the top K; MRR is the mean reciprocal rank of the first relevant source; citation validity is the fraction of citations pointing to retrieved sources; correctness is human/reference-judged answer correctness; abstention measures unsupported-question refusal; injection pass rate measures resistance to malicious document instructions.
