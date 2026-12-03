# Mission: academic-repos (paper repository to showcase quality)

Objective: make this public repository understandable in a minute, reproducible with uv, and free
of identifiable client data, without changing the paper's method or results.

status: active
commits: authorized

Authorizations recorded in the job packet: local change branches and commits, push of the change
branch and a pull request (no merge). Not authorized without the owner's GO: merge to main, force-push,
rename, description, topics, visibility, social preview upload.

## Steps

- [x] Privacy audit of tree and history: current tree has no outputs or data; the first notebook commit had outputs with aggregate sales plots and the full source column list (reported at Gate 0; decision: clean outputs, history replaced only at GO)
- [x] Notebook renamed to Sales_Forecasting.ipynb, metadata cleaned, missing F_48_NP entry restored so it runs top to bottom
- [x] uv project: pyproject.toml with pinned versions, uv.lock, .python-version
- [x] Synthetic data generator (scripts/make_synthetic_data.py)
- [x] README (English) and README.es.md, CITATION.cff, key result figure and 1280x640 social preview from results/model_winners_by_dataset.csv
- [x] Clean-clone reproduction: uv sync, synthetic data, notebook executed in 64 s, figures regenerate byte-identical
- [ ] Push change branch and open pull request
- [ ] Prepare local clean-main branch (single commit, final tree) and verify no sensitive content in its history
