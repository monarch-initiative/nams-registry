---
reference_id: DOI:10.1371/journal.pcbi.1014801
extractor_version: 1
title: Topologically-based parameter inference for agent-based model selection from spatiotemporal cellular data
authors:
- Alyssa R. Wenzel
- Patrick M. Haughey
- Kyle C. Nguyen
- John T. Nardini
- Jason M. Haugh
- Kevin B. Flores
journal: PLOS Computational Biology
year: '2026'
doi: 10.1371/journal.pcbi.1014801
content_type: abstract_only
is_preprint: false
---

# Topologically-based parameter inference for agent-based model selection from spatiotemporal cellular data
**Authors:** Alyssa R. Wenzel, Patrick M. Haughey, Kyle C. Nguyen, John T. Nardini, Jason M. Haugh, Kevin B. Flores
**Journal:** PLOS Computational Biology (2026)
**DOI:** [10.1371/journal.pcbi.1014801](https://doi.org/10.1371/journal.pcbi.1014801)

## Content

Advances in spatiotemporal single-cell imaging have enabled detailed observations of cell population dynamics and intercellular interactions. However, translating these rich data sets into mechanistic insight remains a significant challenge. Agent-based models (ABMs) are a bottom-up computational framework for investigating the emergent behavior of cell populations that can arise from rules defining the interactions between individual neighboring cells, while topological data analysis (TDA) provides robust descriptors of spatial organization. We present TOPAZ (TOpologically-based Parameter inference for Agent-based model optimiZation), a computational pipeline that integrates TDA with approximate Bayesian computation (ABC), approximate approximate Bayesian computation (AABC), and Bayesian model selection to identify biologically plausible ABMs from spatiotemporal cellular data. TOPAZ uses persistent homology to quantify spatial features of cell trajectories and combines this topological information with parameter inference via ABC and AABC and model comparison using the Bayesian information criterion. We validate TOPAZ using simulations of collective fibroblast movement, demonstrating its ability to accurately recover model parameters and distinguish between a baseline ABM and an extended model that incorporates an alignment interaction. Our results and open-source code demonstrate the utility of TOPAZ as an extensible framework for mechanistic inference and model discrimination in spatial single-cell analysis.