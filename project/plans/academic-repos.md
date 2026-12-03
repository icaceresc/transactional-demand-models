# Mission: academic-repos (paper repository to showcase quality)

Objective: make this public repository understandable in a minute, reproducible with uv, and free
of identifiable client data, without changing the paper's method or results.

status: completed
commits: authorized

## Steps

- [x] Privacy audit of tree and history: the current tree had no outputs or data; an early notebook commit had outputs with aggregate sales plots and the full source column list (decision: replace history)
- [x] Notebook renamed to Sales_Forecasting.ipynb, metadata cleaned, missing F_48_NP entry restored so it runs top to bottom
- [x] uv project: pyproject.toml with pinned versions, uv.lock, .python-version 3.12
- [x] Synthetic data generator (scripts/make_synthetic_data.py)
- [x] README (English) and README.es.md, CITATION.cff (validated with cffconvert), key result figure and 1280x640 social preview from results/model_winners_by_dataset.csv
- [x] Clean-clone reproduction: uv sync, synthetic data, notebook executed in 64 s, figures regenerate byte-identical
- [x] Change branch pushed and pull request opened for review
- [x] Single-commit history prepared from this tree and verified free of the removed content

Publication under the owner's GO follows this commit: main replaced by the single-commit history,
description, topics, release and social preview. A request to GitHub Support to purge the old
commits from its caches stays with the owner.
