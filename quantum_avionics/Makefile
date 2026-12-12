PYTHON ?= python3

.PHONY: replay figures nature-figures check test

replay:
	$(PYTHON) -B reproduce/evaluate_coupling.py

figures:
	$(PYTHON) -B reproduce/make_assets.py

nature-figures:
	$(PYTHON) -B scripts/build_nature_figures.py

check:
	$(PYTHON) -B reproduce/check_draft.py

test:
	PYTHONPATH=reproduce $(PYTHON) -B -m unittest \
		uav_joint_assurance_20261028.test_joint \
		uav_tase_manuscript_20261028.analysis.test_gate_comparison \
		uav_tase_manuscript_20261028.analysis.test_gate_pareto
