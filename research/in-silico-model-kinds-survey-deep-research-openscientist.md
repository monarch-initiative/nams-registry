---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-11T17:35:09.761854'
end_time: '2026-12-11T19:02:34.301684'
duration_seconds: 5244.54
template_file: templates/model_kind_survey.md
template_variables:
  parent_class: InSilicoModel
  scope: 'In silico models used as new approach methodologies: computational models
    used in biomedical research, drug development and chemical safety assessment,
    in place of or alongside animal studies. Definitions from those communities come
    first. Where a kind came from another field (engineering for digital twins and
    finite element models, ecology for agent-based models), give the founding paper
    from that field, but the defining source should be one that uses the term in biomedicine
    or toxicology. A model is a kind of representation, not a piece of software: a
    simulator, library or platform that implements models (COPASI, PhysiCell, a PBK
    software suite) is not itself a kind. Name such tools only where they help show
    what a kind is.'
  kind_notes: "- `PBPKModel`: regulatory documents often say physiologically based\
    \ kinetic\n  (PBK) or physiologically based toxicokinetic (PBTK) model. Treat\
    \ these as\n  names for the same kind unless a source distinguishes them, and\
    \ say so if\n  one does.\n- `KineticModel`: the same models are also called ODE\
    \ models, dynamical\n  models, mechanistic models or reaction network models.\
    \ Say which of these\n  names means the same thing as \"kinetic model\" and which\
    \ is broader. Earlier\n  reading found that the SBML Level 3 paper (doi:10.15252/msb.20199110)\
    \ never\n  defines a kinetic model, so it is not a defining source for this kind.\n\
    - `LogicalModel`: earlier reading found that the SBML-qual paper\n  (doi:10.1186/1752-0509-7-135)\
    \ describes logical models. Say whether its\n  wording is an explicit definition,\
    \ and whether a more recent review defines\n  them better.\n- `AgentBasedModel`:\
    \ earlier reading found that the ODD protocol update\n  (doi:10.18564/jasss.4259)\
    \ uses \"ABMs\" without defining them, so it is not a\n  defining source unless\
    \ you find a definition there that was missed.\n  Agent-based models are also\
    \ called individual-based models; say whether the\n  two names mean the same thing.\n\
    - `BiomechanicalModel`: earlier reading found that Erdemir et al. 2012\n  (doi:10.1016/j.jbiomech.2011.11.038)\
    \ define what they mean by a finite\n  element model. NAMO's class name is broader\
    \ than finite element models; say\n  whether \"biomechanical model\" is used for\
    \ models solved by other methods\n  (rigid-body musculoskeletal models, for example),\
    \ and whether those belong\n  in this class.\n- `MetabolicModel`: NAMO's description\
    \ is unfinished, and its one example,\n  the Virtual Physiological Human, is an\
    \ initiative rather than a model. The\n  sources should settle what the kind covers:\
    \ genome-scale constraint-based\n  models, kinetic models of metabolism, whole-body\
    \ metabolic models, or all\n  of these.\n- `DigitalTwin`: the term came from engineering,\
    \ and its use in medicine is\n  recent and contested. Find the definitions used\
    \ in medicine and\n  toxicology, and say what each requires of a model before\
    \ it counts as a\n  digital twin.\n- `MLModel`: NAMO's class covers machine learning\
    \ and other AI models. Say\n  whether the literature treats these as one kind\
    \ or several.\n- `QSARModel`: the regulatory community (OECD, ECHA, EFSA) and\
    \ the\n  cheminformatics community both define QSAR models; give both if they\n\
    \  differ. Say whether (Q)SAR, QSPR and SAR models are one kind or several.\n\
    - `MolecularModel`: NAMO's class groups homology modelling, molecular docking\n\
    \  and molecular dynamics as structure-based models of a biomolecule. Say\n  whether\
    \ the literature has one term for this group, and if so what it is."
  boundaries: "- `KineticModel` and `PBPKModel`: is a PBPK model a kind of kinetic\
    \ model,\n  or a kind in its own right? Quote how pharmacology, toxicology and\n\
    \  systems-biology sources place it.\n- `KineticModel` and `MetabolicModel`: a\
    \ kinetic model of a metabolic pathway\n  could be either. Is the line drawn by\
    \ what is modelled (metabolism) or by\n  how (rate equations versus constraints)?\n\
    - `KineticModel` and `LogicalModel`: continuous versus discrete states, and\n\
    \  the hybrid models that combine them.\n- `KineticModel` and `AgentBasedModel`:\
    \ population-level equations versus\n  individual agents, and the multiscale models\
    \ that combine them.\n- `QSARModel` and `MLModel`: many QSAR models are built\
    \ with machine\n  learning. Is a QSAR model defined by what it predicts from (chemical\n\
    \  structure), so that machine learning is one way to build one, or are they\n\
    \  two kinds?\n- `QSARModel` and `MolecularModel`: descriptor-based versus structure-based,\n\
    \  including 3D-QSAR, which uses three-dimensional structures.\n- `MLModel` and\
    \ the mechanistic kinds: data-driven versus mechanistic, and\n  the hybrid or\
    \ physics-informed models that are both.\n- `DigitalTwin` and the mechanistic\
    \ kinds: when does a personalised\n  mechanistic model (a patient-specific PBPK\
    \ or cardiac model, for example)\n  become a digital twin?"
  adjacent_kinds: "- Quantitative systems pharmacology (QSP) and quantitative systems\n\
    \  toxicology (QST) models.\n- Pharmacokinetic\u2013pharmacodynamic (PK/PD) and\
    \ toxicokinetic\u2013toxicodynamic\n  (TK\u2013TD) models, and classical compartmental\
    \ pharmacokinetic models.\n- In vitro to in vivo extrapolation (IVIVE), which\
    \ may be a method that uses\n  PBPK models rather than a kind of model.\n- Quantitative\
    \ adverse outcome pathway (qAOP) models, which build a model of\n  an adverse\
    \ outcome pathway from data produced by other models.\n- Rule-based models of\
    \ biochemical networks (BioNetGen, Kappa), which are not\n  the same thing as\
    \ rule-based expert systems.\n- Rule-based expert systems and structural alerts\
    \ used in toxicology, and the\n  Cramer classification scheme.\n- Read-across.\n\
    - Defined approaches and integrated approaches to testing and assessment\n  (IATA),\
    \ which may be workflows that combine models rather than models.\n- Genome-scale\
    \ or constraint-based metabolic models, if they turn out not to\n  be what `MetabolicModel`\
    \ means.\n- Multiscale and hybrid models.\n- Computational fluid dynamics models\
    \ of physiology, such as blood flow or\n  airway deposition.\n- Dose\u2013response\
    \ models, including benchmark dose models.\n- Bayesian network and other probabilistic\
    \ network models used for causal or\n  weight-of-evidence reasoning.\n- Foundation\
    \ models and large language models trained on biological or\n  chemical data,\
    \ if the literature treats them as a kind distinct from other\n  machine learning\
    \ models."
  questions: "1. Is a PBPK model a kind of kinetic model? Give the strongest evidence\
    \ on\n   each side, with quotes, and say which reading current regulatory guidance\n\
    \   on PBK models takes.\n2. Are defined approaches, IATA, rule-based expert systems\
    \ and the Cramer\n   classification scheme kinds of in silico model, or something\
    \ else (a\n   workflow, a decision rule, a classification)? Quote how OECD guidance\n\
    \   describes each.\n3. Is a quantitative AOP model a kind of model in its own\
    \ right, or a use of\n   an existing kind (kinetic, Bayesian network, or regression)?\
    \ Quote how the\n   papers that build qAOPs describe what they built.\n4. The\
    \ kinds above are not all defined along one axis. Some are defined by\n   what\
    \ is modelled (metabolism, mechanics, a molecule), some by the\n   formalism (rate\
    \ equations, logical rules, agents), some by how the model\n   is built (learned\
    \ from data) and some by how it is used (a digital twin).\n   For each kind, say\
    \ which axis its defining sources use, and say whether\n   the literature offers\
    \ a classification of in silico models along one\n   axis that NAMO could follow.\
    \ Quote it if so.\n5. Which kinds have no open-access source that defines them\
    \ explicitly?"
  namo_kinds: 'NAMO''s `InSilicoModel`: Computational models that simulate biological
    processes without physical biological components.


    The 10 kinds under it:


    - `AgentBasedModel`: A model that simulates individual agents, usually cells,
    each following its own rules for behaviours such as division, migration, death
    and signalling, so that tissue-level behaviour emerges from their interactions.
    Often spatial and stochastic. Examples: a model of skeletal muscle regeneration
    after injury, a model of tumour cells and immune cells in a tumour microenvironment.
    NAMO links it to see also: https://doi.org/10.18564/jasss.4259; exact mappings:
    MAMO:0000024.

    - `BiomechanicalModel`: A continuum-mechanics model of how a tissue, organ or
    body region deforms or carries load, usually solved by the finite element method
    on a mesh of the anatomy. Its outputs are mechanical quantities such as stress,
    strain and strain rate. Example: a three-dimensional computational model of the
    human head that predicts where brain tissue strain is highest during an impact.
    NAMO links it to see also: https://doi.org/10.1016/j.jbiomech.2011.11.038; related
    mappings: MAMO:0000034.

    - `DigitalTwin`: Computational replicas of biological systems for real-time prediction
    and personalized modeling.

    - `KineticModel`: A mechanistic model whose state variables, such as concentrations,
    cell counts or membrane potentials, change over time according to rate equations.
    Usually a system of ordinary differential equations, but stochastic kinetic formulations
    are included. Examples: a model of calcium homeostasis and bone remodelling, a
    human ventricular action potential model, a within-host viral dynamics model.
    NAMO links it to see also: https://doi.org/10.15252/msb.20199110, https://doi.org/10.1038/nbt1156;
    narrow mappings: MAMO:0000046, MAMO:0000047.

    - `LogicalModel`: A network model in which each component takes one of a small
    number of discrete activity levels, and is updated by logical rules over the levels
    of its regulators. Boolean models, where each component is on or off, are the
    commonest kind; multi-valued and probabilistic Boolean models are included. Often
    derived from a molecular interaction map and exchanged as SBML-qual. NAMO links
    it to see also: https://doi.org/10.1186/1752-0509-7-135, https://doi.org/10.1093/bioinformatics/btv013;
    close mappings: MAMO:0000030; narrow mappings: MAMO:0000053.

    - `MLModel`: Machine Learning and AI-based models for prediction, mechanism inference,
    and hypothesis generation.

    - `MetabolicModel`: A model that simulates the metabolic processes of an organism
    or system. Examples: Virtual Physiological Human, ...

    - `MolecularModel`: Structure-based in silico model of a specific biomolecule
    and its interactions, built from a three-dimensional molecular structure rather
    than from a statistical structure-activity relationship over a compound set. Covers
    comparative/homology modelling, molecular docking, and molecular dynamics. Distinct
    from QSARModel, which predicts activity from molecular descriptors with no explicit
    3D structure, and from MLModel.

    - `PBPKModel`: Physiologically Based Pharmacokinetic models that simulate drug
    absorption, distribution, metabolism, and excretion.

    - `QSARModel`: Quantitative Structure-Activity Relationship models that predict
    chemical/biological activity from molecular structure.'
provider_config:
  timeout: 7200
  max_retries: 3
  parameters:
    allowed_domains: []
    save_artifacts: true
    artifact_max_bytes: 5242880
    artifact_keep_runtime: false
    artifact_extra_extensions: []
    artifact_include_globs: []
    artifact_exclude_globs: []
    max_iterations: 3
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: 10abd2ab-cf70-4a60-8cc0-09e29a03af58
provider_job_url: https://www.openscientist.io/job/10abd2ab-cf70-4a60-8cc0-09e29a03af58
run_metadata:
  job_id: 10abd2ab-cf70-4a60-8cc0-09e29a03af58
citation_count: 34
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_ont_PMC5079481.html
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_PMC5079481.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist PMC5079481
- filename: provenance_ont_PMC6134852.html
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_PMC6134852.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist PMC6134852
- filename: provenance_ont_chylek.html
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_chylek.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist chylek
- filename: provenance_ont_machado.html
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_machado.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist machado
- filename: provenance_ont_machado_pmc.html
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_machado_pmc.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist machado pmc
- filename: provenance_plot_1.json
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_test.json
  path: in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_test.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist test
---

## Question

# Model-kind survey template

## What this survey is for

NAMO, the New Approach Methodologies Ontology, classifies models used in
biomedical research and chemical safety assessment. Its `InSilicoModel` class has
the subclasses listed below. Each subclass's description was written for NAMO; none
is drawn from the literature, and none cites where its wording comes from.

This survey looks for the primary sources that define each kind of model, so that
each NAMO class can cite one. The definitions you find will be checked word for word
against each paper's full text before any of them is recorded, so a quote that is
not an exact substring of its source is worse than no quote.

## The kinds under study

NAMO's `InSilicoModel`: Computational models that simulate biological processes without physical biological components.

The 10 kinds under it:

- `AgentBasedModel`: A model that simulates individual agents, usually cells, each following its own rules for behaviours such as division, migration, death and signalling, so that tissue-level behaviour emerges from their interactions. Often spatial and stochastic. Examples: a model of skeletal muscle regeneration after injury, a model of tumour cells and immune cells in a tumour microenvironment. NAMO links it to see also: https://doi.org/10.18564/jasss.4259; exact mappings: MAMO:0000024.
- `BiomechanicalModel`: A continuum-mechanics model of how a tissue, organ or body region deforms or carries load, usually solved by the finite element method on a mesh of the anatomy. Its outputs are mechanical quantities such as stress, strain and strain rate. Example: a three-dimensional computational model of the human head that predicts where brain tissue strain is highest during an impact. NAMO links it to see also: https://doi.org/10.1016/j.jbiomech.2011.11.038; related mappings: MAMO:0000034.
- `DigitalTwin`: Computational replicas of biological systems for real-time prediction and personalized modeling.
- `KineticModel`: A mechanistic model whose state variables, such as concentrations, cell counts or membrane potentials, change over time according to rate equations. Usually a system of ordinary differential equations, but stochastic kinetic formulations are included. Examples: a model of calcium homeostasis and bone remodelling, a human ventricular action potential model, a within-host viral dynamics model. NAMO links it to see also: https://doi.org/10.15252/msb.20199110, https://doi.org/10.1038/nbt1156; narrow mappings: MAMO:0000046, MAMO:0000047.
- `LogicalModel`: A network model in which each component takes one of a small number of discrete activity levels, and is updated by logical rules over the levels of its regulators. Boolean models, where each component is on or off, are the commonest kind; multi-valued and probabilistic Boolean models are included. Often derived from a molecular interaction map and exchanged as SBML-qual. NAMO links it to see also: https://doi.org/10.1186/1752-0509-7-135, https://doi.org/10.1093/bioinformatics/btv013; close mappings: MAMO:0000030; narrow mappings: MAMO:0000053.
- `MLModel`: Machine Learning and AI-based models for prediction, mechanism inference, and hypothesis generation.
- `MetabolicModel`: A model that simulates the metabolic processes of an organism or system. Examples: Virtual Physiological Human, ...
- `MolecularModel`: Structure-based in silico model of a specific biomolecule and its interactions, built from a three-dimensional molecular structure rather than from a statistical structure-activity relationship over a compound set. Covers comparative/homology modelling, molecular docking, and molecular dynamics. Distinct from QSARModel, which predicts activity from molecular descriptors with no explicit 3D structure, and from MLModel.
- `PBPKModel`: Physiologically Based Pharmacokinetic models that simulate drug absorption, distribution, metabolism, and excretion.
- `QSARModel`: Quantitative Structure-Activity Relationship models that predict chemical/biological activity from molecular structure.

These descriptions are NAMO's working wording, given so you know which kind each
class name means. **Do not search for sources whose wording matches them.** Find how
each modelling community defines its own kind, then say where NAMO's wording agrees
with that, where it is narrower or broader, and where it is wrong.

## Scope

In silico models used as new approach methodologies: computational models used in biomedical research, drug development and chemical safety assessment, in place of or alongside animal studies. Definitions from those communities come first. Where a kind came from another field (engineering for digital twins and finite element models, ecology for agent-based models), give the founding paper from that field, but the defining source should be one that uses the term in biomedicine or toxicology. A model is a kind of representation, not a piece of software: a simulator, library or platform that implements models (COPASI, PhysiCell, a PBK software suite) is not itself a kind. Name such tools only where they help show what a kind is.

## Notes on particular kinds

- `PBPKModel`: regulatory documents often say physiologically based kinetic
  (PBK) or physiologically based toxicokinetic (PBTK) model. Treat these as
  names for the same kind unless a source distinguishes them, and say so if
  one does.
- `KineticModel`: the same models are also called ODE models, dynamical
  models, mechanistic models or reaction network models. Say which of these
  names means the same thing as "kinetic model" and which is broader. Earlier
  reading found that the SBML Level 3 paper (doi:10.15252/msb.20199110) never
  defines a kinetic model, so it is not a defining source for this kind.
- `LogicalModel`: earlier reading found that the SBML-qual paper
  (doi:10.1186/1752-0509-7-135) describes logical models. Say whether its
  wording is an explicit definition, and whether a more recent review defines
  them better.
- `AgentBasedModel`: earlier reading found that the ODD protocol update
  (doi:10.18564/jasss.4259) uses "ABMs" without defining them, so it is not a
  defining source unless you find a definition there that was missed.
  Agent-based models are also called individual-based models; say whether the
  two names mean the same thing.
- `BiomechanicalModel`: earlier reading found that Erdemir et al. 2012
  (doi:10.1016/j.jbiomech.2011.11.038) define what they mean by a finite
  element model. NAMO's class name is broader than finite element models; say
  whether "biomechanical model" is used for models solved by other methods
  (rigid-body musculoskeletal models, for example), and whether those belong
  in this class.
- `MetabolicModel`: NAMO's description is unfinished, and its one example,
  the Virtual Physiological Human, is an initiative rather than a model. The
  sources should settle what the kind covers: genome-scale constraint-based
  models, kinetic models of metabolism, whole-body metabolic models, or all
  of these.
- `DigitalTwin`: the term came from engineering, and its use in medicine is
  recent and contested. Find the definitions used in medicine and
  toxicology, and say what each requires of a model before it counts as a
  digital twin.
- `MLModel`: NAMO's class covers machine learning and other AI models. Say
  whether the literature treats these as one kind or several.
- `QSARModel`: the regulatory community (OECD, ECHA, EFSA) and the
  cheminformatics community both define QSAR models; give both if they
  differ. Say whether (Q)SAR, QSPR and SAR models are one kind or several.
- `MolecularModel`: NAMO's class groups homology modelling, molecular docking
  and molecular dynamics as structure-based models of a biomolecule. Say
  whether the literature has one term for this group, and if so what it is.

## How to choose a defining source

For each kind, prefer a source that meets all three rules, and say which rules each
source you give meets:

1. **It defines the term explicitly**, in a sentence that can be quoted exactly: "A
   ... model is ...", "We define ... as ...", or an equivalent statement of what the
   term means. A sentence that uses the term without defining it does not count,
   however authoritative the paper. Standards and reporting guidelines often use a
   term without defining it; say so when that is what you find.
2. **It reflects current usage in biomedicine or toxicology**: a recent review, a
   consensus or position paper, a community standard, or a regulatory guidance
   document from the modelling community that uses the term. Prefer sources from
   the last ten years. Where an older definition is still the one the field cites,
   give it and say that it is still cited.
3. **It is open access**, so the quote can be checked against the full text. Say
   how you know it is open: a PMC id, a publisher open-access licence, or an open
   repository copy. Give a source that is not open access only when no open one
   defines the term, and say so.

Give up to three defining sources per kind, best first. More than one is useful when
communities define the kind differently: a regulatory definition beside an
academic one, or a pharmacology definition beside a systems-biology one. Where they
differ, quote each and say what the difference is.

Separately, name the **founding paper** for each kind: the paper usually credited
with introducing it, or the earliest you can find that uses the term in its current
sense. This is history, not a definition. Give it even when it defines nothing, and
say whether it does.

## Boundaries between kinds

For each pair below, say where one kind ends and the other begins, as the
literature draws it, with quotes. Where the literature disagrees, quote both sides.
Where a model is commonly described as belonging to both, give an example with its
reference, and say what that implies for a classification that puts each model
under one class.

- `KineticModel` and `PBPKModel`: is a PBPK model a kind of kinetic model,
  or a kind in its own right? Quote how pharmacology, toxicology and
  systems-biology sources place it.
- `KineticModel` and `MetabolicModel`: a kinetic model of a metabolic pathway
  could be either. Is the line drawn by what is modelled (metabolism) or by
  how (rate equations versus constraints)?
- `KineticModel` and `LogicalModel`: continuous versus discrete states, and
  the hybrid models that combine them.
- `KineticModel` and `AgentBasedModel`: population-level equations versus
  individual agents, and the multiscale models that combine them.
- `QSARModel` and `MLModel`: many QSAR models are built with machine
  learning. Is a QSAR model defined by what it predicts from (chemical
  structure), so that machine learning is one way to build one, or are they
  two kinds?
- `QSARModel` and `MolecularModel`: descriptor-based versus structure-based,
  including 3D-QSAR, which uses three-dimensional structures.
- `MLModel` and the mechanistic kinds: data-driven versus mechanistic, and
  the hybrid or physics-informed models that are both.
- `DigitalTwin` and the mechanistic kinds: when does a personalised
  mechanistic model (a patient-specific PBPK or cardiac model, for example)
  become a digital twin?

Report any other boundary you find disputed or unclear, in the same way.

## Kinds NAMO does not have

Report every kind of model you come across that is close to the kinds
above but is not one of them. A kind NAMO lacks is a finding, not something to leave
out because it was not asked for. Some candidates, which are incomplete and may be
wrong; confirm, correct or reject each, and add others:

- Quantitative systems pharmacology (QSP) and quantitative systems
  toxicology (QST) models.
- Pharmacokinetic–pharmacodynamic (PK/PD) and toxicokinetic–toxicodynamic
  (TK–TD) models, and classical compartmental pharmacokinetic models.
- In vitro to in vivo extrapolation (IVIVE), which may be a method that uses
  PBPK models rather than a kind of model.
- Quantitative adverse outcome pathway (qAOP) models, which build a model of
  an adverse outcome pathway from data produced by other models.
- Rule-based models of biochemical networks (BioNetGen, Kappa), which are not
  the same thing as rule-based expert systems.
- Rule-based expert systems and structural alerts used in toxicology, and the
  Cramer classification scheme.
- Read-across.
- Defined approaches and integrated approaches to testing and assessment
  (IATA), which may be workflows that combine models rather than models.
- Genome-scale or constraint-based metabolic models, if they turn out not to
  be what `MetabolicModel` means.
- Multiscale and hybrid models.
- Computational fluid dynamics models of physiology, such as blood flow or
  airway deposition.
- Dose–response models, including benchmark dose models.
- Bayesian network and other probabilistic network models used for causal or
  weight-of-evidence reasoning.
- Foundation models and large language models trained on biological or
  chemical data, if the literature treats them as a kind distinct from other
  machine learning models.

For each adjacent kind, give the same evidence as for a listed kind (defining
quotes, founding paper, boundaries), and say where it would sit in NAMO: as a new
subclass of `InSilicoModel`, as a subclass of one of the kinds above, as a synonym
of one of them, or outside `InSilicoModel` altogether. Give the reason. Say when
something is better described as a method applied to models, a workflow combining
several models, or a use of a model, than as a kind of model in its own right.

## Specific questions

1. Is a PBPK model a kind of kinetic model? Give the strongest evidence on
   each side, with quotes, and say which reading current regulatory guidance
   on PBK models takes.
2. Are defined approaches, IATA, rule-based expert systems and the Cramer
   classification scheme kinds of in silico model, or something else (a
   workflow, a decision rule, a classification)? Quote how OECD guidance
   describes each.
3. Is a quantitative AOP model a kind of model in its own right, or a use of
   an existing kind (kinetic, Bayesian network, or regression)? Quote how the
   papers that build qAOPs describe what they built.
4. The kinds above are not all defined along one axis. Some are defined by
   what is modelled (metabolism, mechanics, a molecule), some by the
   formalism (rate equations, logical rules, agents), some by how the model
   is built (learned from data) and some by how it is used (a digital twin).
   For each kind, say which axis its defining sources use, and say whether
   the literature offers a classification of in silico models along one
   axis that NAMO could follow. Quote it if so.
5. Which kinds have no open-access source that defines them explicitly?

## Output

A structured report with:

1. **One section per kind**, listed kinds first and then adjacent ones, each with:
   - the defining quote or quotes, each with the DOI (or PMID where there is no
     DOI), the section or page it sits in (abstract, introduction, a numbered
     section, a glossary, a box, a table), whether the full text is open access and
     how you know, and which of the three rules it meets;
   - the founding paper, its DOI or PMID, its year, and whether it defines the term;
   - other names the kind goes by, each with a source that uses it, and whether
     the name means exactly the same thing, something narrower, something broader,
     or something related;
   - terms for the kind in published vocabularies or ontologies (for example MAMO,
     EDAM, NCIT, SIO, OBI or STATO), with their identifiers, only where you found
     the term itself; never construct an identifier;
   - how NAMO's description compares with the sources: agrees, narrower, broader,
     or wrong, and why;
   - its boundaries with the neighbouring kinds.
2. **A table of kinds**: NAMO class (or proposed name, for an adjacent kind),
   defining source, DOI, open access (yes or no), year, rules met (1, 2, 3),
   founding paper, founding year, and NAMO's wording compared (agrees, narrower,
   broader, wrong).
3. **A table of boundaries**: the two kinds, where the line falls, whether the
   literature agrees, and the key quote on each side.
4. **A table of adjacent kinds**: proposed name, defining source, where it would
   sit in NAMO, and why.
5. **The answers to the specific questions**, each with its evidence.
6. **How the search was done**: the databases and queries used, how many papers
   you read in full and how many from the abstract only, and for which kinds you
   could not find a source meeting all three rules.

Every factual claim carries a DOI or PMID. Every quote is an exact substring of its
source, copied without paraphrase, ellipsis or correction, and says whether it is
from the abstract or the full text. Never invent an identifier or a quote; where you
could not find a source, say so. "No open-access source defines this term" is a
useful finding.


## Output

# Model-kind survey for NAMO: where each kind is defined, and by whom

## How to read the quotes in this report

Every quote was tested as a literal substring of its source after whitespace normalisation only. Quotes marked **EXACT** are substrings of the entity-unescaped full-text XML as served by Europe PMC or NCBI eutils, which proves that no inline markup interrupts the span. Quotes marked **abstract** are substrings of the `abstractText` field of the Europe PMC record. Quotes marked **PDF-extract** were taken character for character from a PDF or HTML extraction by a delegated agent; those documents are not in Europe PMC and the analysis executor cannot reach them, so they rest on one extraction rather than two. Typography inside quotes (curly quotation marks, the en dash in "dose–response" and "Structure–Property", the "kinetic mode" typo in Le Novère 2015) is reproduced as printed in the source. Quotes that failed verification appear only in the rejected-quotes list in section 7, never in the body.

No source was chosen because its wording resembles NAMO's. Each kind was searched under the names its own community uses, and the comparison with NAMO comes after the evidence.

---

## Summary

Nine of NAMO's ten kinds can now cite an open-access primary source that defines the term in a quotable sentence. The two gaps that stood through most of this survey, `KineticModel` and `QSARModel`, were closed late by targeted full-text retrieval through NCBI eutils after the Europe PMC full-text endpoint had failed on those papers. Kinetic models are defined by Bekiaris and Klamt 2026 (doi 10.1126/sciadv.aeb3022, PMC12822651, CC BY-NC) as "differential equations where the metabolite concentrations are the state variables, whose dynamics are governed by kinetic rate laws", and QSAR by Luechtefeld and Hartung 2017 (doi 10.14573/altex.1710141, PMC5848496, CC BY). `MLModel` is the one kind left without an open-licensed definition of the kind itself: its best definition is the glossary of the EMA reflection paper EMA/CHMP/CVMP/83833/2023, free to read under a reproduction permission.

Three NAMO descriptions disagree with the usage they name. `DigitalTwin` is wrong on two counts: it requires "real-time prediction", which the medical literature explicitly waives, and it describes "biological systems" where every source requires one individual. `BiomechanicalModel` is narrower than usage, because requiring continuum mechanics solved by finite elements excludes the multibody musculoskeletal models that the field calls biomechanical. `PBPKModel` is narrower than regulatory usage, because restricting the kind to drugs excludes the industrial chemicals, cosmetics ingredients and pesticides that OECD GD 331 is written for. `MetabolicModel` is unfinished, and its single example, the Virtual Physiological Human, is a research initiative and not a model.

The ten kinds are not siblings on one axis. Their defining sentences use six: mathematical form (kinetic, logical), specification level (agent-based), parameterisation and anatomy (PBPK), subject matter or scale (metabolic, molecular, biomechanical), parameter provenance (machine learning, QSAR), and relation to one individual (digital twin). No single-axis classification of in silico models was found in any source searched. MAMO, the only published vocabulary NAMO maps to, is itself mixed-axis: 106 terms, 58 model classes, 3 with any annotation text and none of those a definition. All six MAMO identifiers NAMO asserts resolve to the labels NAMO intends, so the mappings are referentially correct and definitionally empty. The founding papers tell the same story from the other end: of the seven traced, not one defines the kind it founded. Hodgkin and Huxley 1952 write about "a model nerve" without saying what a model is, Edwards and Palsson 2000 never use the words "genome-scale" or "constraint-based", and the 2020 ODD protocol prescribes how to describe an agent-based model while defining nothing.

{{figure:plot_4.png|caption=Survey state for the ten NAMO kinds as recorded in iteration 3, before the late full-text retrievals. Filled squares mark which of the three rules the best available source met, followed by the axis that definition uses and the verdict on NAMO's wording. The counts shown (9 explicit, 8 current, 7 open access) are superseded by the final figures of 10, 9 and 9, because the Bekiaris and Klamt kinetic definition and the Luechtefeld and Hartung QSAR definition arrived after this figure was drawn.}}

---

## Key findings

### Finding 1: kinetic models do have an open-access definition, and it comes paired with its own contrast class

Three search strategies over open-access Europe PMC abstracts failed to find any definitional sentence for "kinetic model", returning only usage such as the full-text EXACT sentence from PMC10138937 (doi 10.3390/ijms24087296, CC BY): "However, the development of kinetic models is a complex and time-consuming process." That failure was an artefact of searching abstracts. Abstracts define a kind only when the paper is about the kind itself, and kinetic modelling is an everyday tool whose definition lives in introductions.

Retrieving full text directly closed the gap. Bekiaris and Klamt 2026, *COBRA-k: A powerful framework bridging constraint-based and kinetic metabolic modeling*, Science Advances, doi 10.1126/sciadv.aeb3022, [PMID: 41564185](https://pubmed.ncbi.nlm.nih.gov/41564185/), PMC12822651, CC BY-NC 4.0, Introduction, EXACT: "In contrast, kinetic models are based on differential equations where the metabolite concentrations are the state variables, whose dynamics are governed by kinetic rate laws describing the metabolic fluxes as functions of the metabolite (and enzyme) concentrations". The same paragraph defines the contrast class: "The first, constraint-based reconstruction and analysis (COBRA), centers around the investigation of steady-state flux distributions in metabolic networks and is based on linear constraints such as mass balances and flux bounds". A second sentence from the same paper, in "Derivation of the COBRA-k modeling approach", EXACT: "A kinetic model of a metabolic network is usually described by the following system of ordinary differential equations".

Two further open-access sources corroborate. Cook et al. 2026, doi 10.1371/journal.pcbi.1014227, [PMID: 42008579](https://pubmed.ncbi.nlm.nih.gov/42008579/), PMC13132423, CC BY 4.0, Introduction, EXACT: "Kinetic metabolic models, constructed using a system of ordinary differential equations, describe the temporal dynamics of metabolic networks." Machado et al. 2011, *Modeling formalisms in Systems Biology*, AMB Express 1:45, doi 10.1186/2191-0855-1-45, [PMID: 22141422](https://pubmed.ncbi.nlm.nih.gov/22141422/), PMC3285092, CC BY 2.0, section "Differential equations", EXACT: "Differential equations describe the rate of change of continuous variables." and "However, building ODE models requires insight into the reaction mechanisms to select the appropriate rate laws, and experimental data to estimate the kinetic parameters."

Le Novère 2015, doi 10.1038/nrg3885, [PMID: 25645874](https://pubmed.ncbi.nlm.nih.gov/25645874/), PMC4604653, remains the clearest review-level treatment and remains unusable under rule 3. Its PMC permissions block reads "This file is available to download for the purposes of text mining, consistent with the principles of UK copyright law", which is a free author manuscript and not an open licence. Its definitional sentences, EXACT from full text, section "Quantitative kinetic models": "The most common approach used to model molecular networks is based on the application of systems theory to chemical kinetics." and "A state variable of the model represents the quantity of a molecular species (such as a metabolite concentration), an amount of mRNA or the activity of a gene." Record them as evidence of consensus, cite Bekiaris and Klamt for the class.

Effect of this finding on the survey arithmetic: the count of kinds meeting all three rules moves from 7 to 8.

### Finding 2: QSAR has an open-access definition, and the sharpest one is not open access

Mining 100 open-access abstracts containing QSAR returned only purpose statements, the best being PMC13835999 (doi 10.1186/s12859-026-06719-2, CC BY), abstract, EXACT: "The Quantitative Structure-Activity Relationship (QSAR) model is a helpful computational tool to estimate bioactivity of compounds." That states what a QSAR model is for and not what it is.

The open-access definition is in Luechtefeld T, Hartung T 2017, *Computational Approaches to Chemical Hazard Assessment*, ALTEX 34:459-478, doi 10.14573/altex.1710141, [PMID: 29101769](https://pubmed.ncbi.nlm.nih.gov/29101769/), PMC5848496, CC BY 4.0, section "1 Introduction", EXACT (curly quotation marks are in the source): "The term “quantitative structure activity relationship” (QSAR) is used to describe quantitative relationships between chemical structures and properties."

The sharpest definition is in Muratov et al. 2020, *QSAR without borders*, Chem Soc Rev 49:3525-3564, doi 10.1039/d0cs00098a, [PMID: 32356548](https://pubmed.ncbi.nlm.nih.gov/32356548/), PMC8008490, which fails rule 3 (PMC permissions: "This file is available for text mining. It may also be used consistent with the principles of fair use under the copyright law."). Introduction, EXACT: "QSAR models are developed by establishing empirical, linear or non-linear relationships between values of chemical descriptors computed from molecular structure and experimentally measured properties or bioactivities of those molecules, followed by application of these models to predict or design novel chemicals with desired properties." and "Classical QSAR is defined by linear (regression) models derived from a set of small molecules sharing the same (target-specific) biological activity."

QSPR has its own open-access definition. Šícho et al. 2024, doi 10.1186/s13321-024-00908-y, [PMID: 39543652](https://pubmed.ncbi.nlm.nih.gov/39543652/), PMC11566221, CC BY 4.0, first sentence of the Introduction, EXACT (the dash is an en dash in the source): "Quantitative Structure–Property Relationship (QSPR) modelling can be described as the application of empirical methods (i.e. statistical and machine learning (ML) approaches) to find the mathematical relationship between molecular structure and a property of interest". Plain SAR has no stand-alone open-access definition: Muratov defines it only indirectly, through "SAR discontinuities 21 occur when small structural modifications lead to very large biological potency changes". The regulatory definition is in OECD Guidance Document 69 (2007), glossary pp. 148-151, free to read without an open licence.

The count of kinds meeting all three rules moves from 8 to 9. `MLModel` is the remaining exception.

### Finding 3: NAMO is wrong about digital twins on two separate points

Every source found requires the twin to be tied to one individual, and the medical literature explicitly waives the real-time requirement that NAMO imports from engineering.

Corral-Acero et al. 2020, doi 10.1093/eurheartj/ehaa159, [PMID: 32128588](https://pubmed.ncbi.nlm.nih.gov/32128588/), PMC7774470, CC BY, Introduction, EXACT (typographic single quotes are in the source): "In health care, the 'digital twin' denotes the vision of a comprehensive, virtual tool that integrates coherently and dynamically the clinical data acquired over time for an individual using mechanistic and statistical models." Bruynseels et al. 2018, doi 10.3389/fgene.2018.00031, [PMID: 29487613](https://pubmed.ncbi.nlm.nih.gov/29487613/), PMC5816748, CC BY, EXACT: "A Digital Twin in engineering consists of a particular artifact and a computer model that closely reflects the state of that artifact." Katsoulakis et al. 2024, doi 10.1038/s41746-024-01073-0, PMC10960047, CC BY, Background, EXACT: "The virtual models, called the digital twins, are a virtual representation of objects spanning their development and progression lifecycles to help in the overall decision making."

Viceconti et al. 2023 (arXiv:2304.06678, CC BY; journal version doi 10.1109/JBHI.2023.3323688, paywalled) states the individualisation requirement and rejects real-time coupling, PDF-extract: "The most important feature of a DTH is that it must model an individual; thus, population models are not DTH." and "But what makes it a twin is that it is informed by personal patient data at least once in its entire lifecycle." The founding engineering definition does require it: Glaessgen and Stargel 2012, AIAA 2012-1818, doi 10.2514/6.2012-1818, US Government work, PDF-extract: "A Digital Twin is an integrated multiphysics, multiscale, probabilistic simulation of an as-built vehicle or system that uses the best available physical models, sensor updates, fleet history, etc., to mirror the life of its corresponding flying twin." The field is split on real time and agreed on individualisation, so NAMO should drop the former and add the latter.

### Finding 4: PBK, PBPK, PBBK and PBTK are one kind, on the explicit ruling of the guidance that governs their regulatory use

OECD Guidance Document 331 (2021), doi 10.1787/d0de241f-en, Section 1.3 p. 14, PDF-extract: "PBK models are a mathematical representation (based on ordinary differential equations) of biological processes in the body." Its glossary, pp. 76-77, states that "PBK, PBPK, PBBK and PBTK are synonyms". WHO/IPCS Harmonization Project Document 9 (2010) supports the PK/TK half of that equation in footnote 1 to its Section 1.1. One class with three exact synonyms is the right encoding.

Two negatives from the same reading. OECD GD 331 nowhere calls a PBK model a "mechanistic model", so that phrase should not be attributed to the OECD; Jones and Rowland-Yeo do call PBPK "a quantitative mechanistic framework". The OECD document that sets out the validation principles for (Q)SAR models contains no definition of a (Q)SAR model.

### Finding 5: not one of the seven founding papers traced defines the kind it founded

This was checked directly rather than assumed, and it held in every case where text could be retrieved.

Grimm et al. 2020, *The ODD Protocol for Describing Agent-Based and Other Simulation Models*, JASSS 23(2):7, doi 10.18564/jasss.4259, gold open access (OpenAlex records the best OA location with licence `cc-by-sa`), full text read. It prescribes description and defines nothing. Abstract, EXACT: "The Overview, Design concepts and Details (ODD) protocol for describing Individual- and Agent-Based Models (ABMs) is now widely accepted and used to document such models in journal articles." The nearest it comes to a demarcation criterion, EXACT: "Only a few parts of the ODD protocol apply specifically to ABMs. Those parts are all in the “5. Design concepts” element, especially emergence (of behaviour), adaptation, objectives, learning, prediction, sensing, and collectives. Other ODD elements are relevant to any simulation model. Thus, it seems possible to describe any simulation model with ODD."

It does settle the synonymy question. Opening sentence of the introduction, EXACT: "Individual- or agent-based models (ABMs in the following) began to be widely applied in ecology in the 1990s and in the social and social-ecological sciences in about 2000". The conclusion treats the split as terminological history, EXACT: "ODD has already contributed to unifying agent-based science by connecting the previously separate bodies of literature that used the terms “agent-based” and “individual-based”". Agent-based model and individual-based model are one kind.

Hodgkin and Huxley 1952, doi 10.1113/jphysiol.1952.sp004764, [PMID: 12991237](https://pubmed.ncbi.nlm.nih.gov/12991237/), PMC1392413, free in PMC, full text read from the scanned OCR layer. The word "model" occurs 11 times without definition. Part III opens, EXACT: "The remainder of this paper will be devoted to calculations of the electrical behaviour of a model nerve whose properties are defined by the equations which were fitted in Part II to the voltage clamp records described in the earlier papers of this series." Their own hedge, EXACT: "The agreement must not be taken as evidence that our equations are anything more than an empirical description of the time-course of the changes in permeability to sodium and potassium."

Edwards and Palsson 2000, PNAS 97:5528-5533, doi 10.1073/pnas.97.10.5528, [PMID: 10805808](https://pubmed.ncbi.nlm.nih.gov/10805808/), PMC25862, free in PMC with a 2000 NAS copyright line and no CC licence, full text read. "genome-scale" does not occur; "constraint-based" does not occur; "in silico model" occurs once. They define their own coinage instead, EXACT: "In this manuscript, we have used the biochemical literature, the annotated genome sequence data, and strain-specific information, to formulate an organism scale in silico representation of the Escherichia coli MG1655 metabolic capabilities." And they distance the work from modelling as then understood, EXACT: "The in silico analysis presented herein is not the typical metabolic modeling; more appropriately, the analysis can be thought of as a constraining approach."

Varma and Palsson 1994, Appl Environ Microbiol 60:3724-3731, doi 10.1128/aem.60.10.3724-3731.1994, [PMID: 7986045](https://pubmed.ncbi.nlm.nih.gov/7986045/), PMC201879, free in PMC without a CC licence, gives a usable characterisation in its abstract, EXACT: "Flux balance models of metabolism use stoichiometry of metabolic pathways, metabolic demands of growth, and optimality principles to predict metabolic flux distribution and cellular growth under specified environmental conditions." It is a validation of pre-existing flux balance models and is not the founding paper for them; "flux balance analysis" occurs once in the whole text, attributed to an earlier reference, and "genome", "genome-scale" and "in silico" do not occur.

McCammon, Gelin and Karplus 1977, doi 10.1038/267585a0, [PMID: 301613](https://pubmed.ncbi.nlm.nih.gov/301613/), paywalled, abstract only: the phrase "molecular dynamics" does not appear in it, and the technique is named descriptively as "solving the equations of motion for the atoms with an empirical potential energy function".

Celada and Seiden 1992, doi 10.1016/0167-5699(92)90135-T, [PMID: 1575893](https://pubmed.ncbi.nlm.nih.gov/1575893/), abstract only (the nominally CC BY-NC-ND publisher PDF returns HTTP 403 and there is no repository copy). Neither "agent-based" nor "individual-based" appears in title or abstract, and the abstract's own statement that the preceding decade saw "a growing number of simulations of the immune system" argues against calling it the first immunological ABM. It is a founding citation for the IMMSIM line specifically.

Kauffman 1969 (doi 10.1016/0022-5193(69)90015-0, [PMID: 5803332](https://pubmed.ncbi.nlm.nih.gov/5803332/)) and Teorell 1937 could not be retrieved at all. Kauffman is closed at Elsevier with no abstract in PubMed, Europe PMC or Semantic Scholar, so whether it uses the words "Boolean" or "logical model" is unknown. Teorell 1937 is a pre-digital journal with no DOI; the citation is supported only by catalogue records for two companion papers in Archives Internationales de Pharmacodynamie et de Thérapie 57 (pp. 205-225 and pp. 226-240). Hansch and Fujita 1964 (doi 10.1021/ja01062a035) is paywalled and absent from Europe PMC, so no claim is made about whether it uses "QSAR". Two retrieved papers attribute the founding: Cherkasov et al. 2014, EXACT, "More than fifty years have passed since the field of Quantitative Structure-Activity Relationships (QSAR) modeling was founded by Corwin Hansch."; Czub et al. 2022 (doi 10.3390/pharmaceutics14071415, [PMID: 35890310](https://pubmed.ncbi.nlm.nih.gov/35890310/), PMC9319483, CC BY), EXACT, "The first successful QSAR model was developed in the 1960s by Hansch and Fujita".

### Finding 6: the standard PBPK founding citation carries a bibliographic error

Jones and Rowland-Yeo 2013 (doi 10.1038/psp.2013.41, [PMID: 23945604](https://pubmed.ncbi.nlm.nih.gov/23945604/), PMC3828005, CC BY-NC-ND) asserts the 1937 origin correctly in prose, full text EXACT: "The concept of PBPK modeling is not new. Indeed, the use of multicompartmental models, incorporating biological and physiological components for the simulation of PK data was introduced by Teorell as early as 1937." The superscript on that sentence is reference 5, and reference 5 in the article's own XML is "Teorell T. Studies on the diffusion effect upon ionic distribution: II. Experiments on ionic accumulation. J. Gen. Physiol. 1937;21:107–122." That is a different Teorell 1937 paper, on ionic diffusion across membranes ([PMID: 19873036](https://pubmed.ncbi.nlm.nih.gov/19873036/), PMC2141929), with nothing to do with drug distribution kinetics. Anyone tracing the PBPK founding citation through this widely read review inherits the error. NAMO should cite the Archives Internationales papers directly, with the caveat that they are not digitised.

### Finding 7: a quantitative AOP is an assembly of models aligned to key events, and both readings of "is it a kind?" are attested

Conolly et al. 2017, doi 10.1021/acs.est.6b06230, [PMID: 28355063](https://pubmed.ncbi.nlm.nih.gov/28355063/), PMC6134852 (NIH author manuscript, free to read, no CC licence), abstract, EXACT: "A quantitative adverse outcome pathway (qAOP) consists of one or more biologically based, computational models describing key event relationships linking a molecular initiating event (MIE) to an adverse outcome." Full text, section "Attributes of a qAOP", EXACT: "However, one attribute of qAOPs that differentiates them from other types of biologically based models is that they align, specifically, with KEs defined in an AOP."

Spinu et al. 2020, doi 10.1007/s00204-020-02774-7, [PMID: 32424443](https://pubmed.ncbi.nlm.nih.gov/32424443/), PMC7261727, CC BY 4.0, reports that the published definitions split three ways, full text EXACT: "Therefore, whilst the first type of qAOP can be regarded as an extension of a qualitative AOP with empirical data, the second and third types of qAOP are mathematical models, distinguished according to the type of modelling approach." It also carries the OECD 2016 definition as a quotation within a quotation: "an assembly of KEs supported by descriptions of how the KEs can be measured and the accuracy and precision with which the measurements are made along with KERs supported by quantitative understanding of what magnitude and/or duration of change in the upstream KE is needed to evoke some magnitude of change in the downstream KE". The OECD document itself was not retrieved, so that wording should be cited as reported by Spinu.

The AOP itself is not a model. Ankley et al. 2010, doi 10.1002/etc.34, [PMID: 20821501](https://pubmed.ncbi.nlm.nih.gov/20821501/), `isOpenAccess: N`, abstract, EXACT: "An AOP is a conceptual construct that portrays existing knowledge concerning the linkage between a direct molecular initiating event and an adverse outcome at a biological level of organization relevant to risk assessment."

The correct placement in NAMO: qAOP is a use of existing kinds, an assembly whose components are ODE models, Bayesian networks or empirical response-response functions, distinguished by alignment to AOP key events rather than by any property of the mathematics.

### Finding 8: IVIVE is a procedure that consumes models

Benschop et al. 2026, doi 10.1016/j.crtox.2026.100318, [PMID: 42825057](https://pubmed.ncbi.nlm.nih.gov/42825057/), PMC13628674, CC BY-NC-ND, Introduction, EXACT: "Quantitative in vitro to in vivo extrapolation (QIVIVE) is an essential part of NGRA, as QIVIVE is seen as the combination of extrapolation steps that are needed to translate results from in vitro methods to quantitative in vivo predictions." The same paper adopts a definition from Chang et al. 2022, quoted within it: "The extrapolation of an in vitro concentration and bioactivity measurement to an in vivo dose and toxicological endpoint, by a combination of toxicokinetic and toxicodynamic modeling." Moreau et al. 2024, doi 10.3389/ftox.2024.1373325, [PMID: 38665213](https://pubmed.ncbi.nlm.nih.gov/38665213/), PMC11043521, CC BY, abstract, EXACT: "Quantitative in vitro to in vivo extrapolation (QIVIVE) can translate in vitro concentrations into in-life exposures with physiologically-based pharmacokinetic (PBPK) modelling and provide estimates of the likelihood of harmful effects from expected exposures." A combination of extrapolation steps that uses PBPK and toxicodynamic models is not itself a kind of model, and belongs outside `InSilicoModel`.

### Finding 9: rule-based biochemical models and Bayesian networks are both defined, and only one of them has a CC-licensed definition

Rule-based models. Harris et al. 2016, doi 10.1093/bioinformatics/btw469, [PMID: 27402907](https://pubmed.ncbi.nlm.nih.gov/27402907/), PMC5079481, free in PMC with "All rights reserved", Introduction, EXACT: "Instead of manually enumerating all possible species and reactions that can exist within a system, a rule-based model defines only the reactive motifs within macromolecular complexes and the interactions and modifications that involve those motifs." Chylek et al. 2014, doi 10.1002/wsbm.1245, [PMID: 24123887](https://pubmed.ncbi.nlm.nih.gov/24123887/), PMC3947470, NIH author manuscript, abstract, EXACT: "A rule-based model comprises a set of rules, which can be processed by general-purpose simulation and analysis tools to achieve different objectives (e.g., to perform either a deterministic or stochastic simulation)." The only CC-licensed definition is Machado et al. 2011 (PMC3285092, CC BY 2.0), EXACT: "In rule-based formalisms the species are defined in a structured manner and support multiple states. The reaction rules are defined as transformations of classes of species, avoiding the need for specifying one reaction per each possible state of a species."

Bayesian networks. Machado et al. 2011, EXACT: "Their nodes represent random variables (discrete or continuous) and the edges represent conditional dependencies, forming a directed acyclic graph. Each node contains a probabilistic function that is dependent on the values of its input nodes." Spinu et al. 2020, CC BY, EXACT: "Bayesian networks use a directed acyclic graph (DAG) to represent conditional probability relationships. Each node in the network corresponds to a KE or additional variable, e.g. physicochemical properties, while edges show the conditional dependencies between two KEs that form a KER." Both are clean subclasses of `InSilicoModel` on the mathematical-form axis, and the Bayesian network is also a candidate component of a qAOP.

### Finding 10: the benchmark dose is a dose level, and EFSA never defines "dose-response model" in one sentence

EFSA Scientific Committee 2022, doi 10.2903/j.efsa.2022.7584, [PMID: 36304832](https://pubmed.ncbi.nlm.nih.gov/36304832/), PMC9593753, CC BY-ND 4.0, section 2.3.2, EXACT (the dashes are en dashes in the source): "The benchmark dose (BMD) is a dose level, estimated from the fitted dose–response curve, associated with a specified change in response relative to the control group (background response), the benchmark response (BMR)". The BMD is a dose level and not a model. The dose-response model is specified component by component rather than defined, EXACT: "The statistical model is defined by the following components: the distribution of the response at a specified dose level (i.e. describing the ‘within‐group variation’, the variability between individual observations at a specified dose)." So in EFSA's treatment a dose-response model is a statistical model, a response distribution plus a function of dose for its central location. Five targeted full-text searches for a one-sentence definition found none.

### Finding 11: MAMO's identifiers resolve correctly and carry no definitions

Queried through the EBI OLS4 API on 2026-12-11, MAMO holds 106 terms, of which 58 are model classes. Only 3 carry any annotation text, and none of those 3 is a definition: agent-based model carries "Synonym: multi-agent model", constraint-based model carries "Can be analysed using flux balance analysis", and rule-based model carries a usage remark. All six identifiers NAMO asserts resolve to the intended labels: MAMO:0000024 agent-based model, MAMO:0000034 finite element spatial model, MAMO:0000046 ordinary differential equation model, MAMO:0000047 stochastic differential equation model, MAMO:0000030 logical model, MAMO:0000053 boolean model. The mappings are referentially correct and definitionally empty, so NAMO must supply its own definitions and cannot inherit them. NAMO itself is not published in OLS4 (HTTP 404), is not registered in Bioregistry (HTTP 404), and PubMed returns no paper for the New Approach Methodologies Ontology, so there is no NAMO-side published text to quote against. The comparisons in this report are made against the class wording supplied in the brief.

{{figure:plot_2.png|caption=MAMO's placement of model kinds. Parent assertions mix application-domain parents (physiologically based pharmacokinetic model under pharmacokinetic model under pharmacometrics model) with mathematical-form parents (ordinary differential equation model under differential equation model) in the same ontology, which is coherent only if the branches are different axes. NAMO is absent from OLS4 and Bioregistry.}}

---

## One section per kind

### AgentBasedModel

**Defining sources.** (1) PLoS Computational Biology 2026, doi 10.1371/journal.pcbi.1014801, PMC13641708, CC BY, abstract, EXACT: "Agent-based models (ABMs) are a bottom-up computational framework for investigating the emergent behavior of cell populations that can arise from rules defining the interactions between individual neighboring cells". Rules met: 1, 2, 3. (2) DeAngelis and Grimm 2014, doi 10.12703/P6-39, [PMID: 24991416](https://pubmed.ncbi.nlm.nih.gov/24991416/), PMC4047944, CC BY-NC, abstract, EXACT: "Individual-based models simulate populations and communities by following individuals and their properties." Rules 1 and 3 fully, rule 2 partly, since it is ecology.

**Founding paper.** Celada and Seiden 1992 for the biomedical IMMSIM line, which does not define the term and is probably not the first. The ecological line runs from the 1970s.

**Other names.** Individual-based model is the same kind, settled by the ODD 2020 text quoted in finding 5. MAMO records multi-agent model as a synonym.

**Vocabularies.** MAMO:0000024, parent computational model, no definition.

**NAMO comparison.** <i class="fa-solid fa-scale-balanced"></i> Agrees on the defining feature and is narrower on the agents: both defining sources allow any individual, so "usually cells" is narrower than the term. "Often spatial and stochastic" is correctly hedged. NAMO's see-also, the ODD update, prescribes description and defines nothing, which is the right thing for a see-also and the wrong thing for a definition citation.

### BiomechanicalModel

**Defining sources.** (1) Carniel et al. 2020, doi 10.3390/bioengineering7020048, [PMID: 32486216](https://pubmed.ncbi.nlm.nih.gov/32486216/), PMC7357080, CC BY, Section 2, EXACT up to the trailing citation bracket: "The biomechanical model of a biological structure aims at describing its mechanical behavior, as the deformation of the structure when mechanical loads act on the structure itself". (2) Seth et al. 2018, doi 10.1371/journal.pcbi.1006223, [PMID: 30048444](https://pubmed.ncbi.nlm.nih.gov/30048444/), PMC6061994, EXACT: "We define a Model to be a codified description of the form (topology) and function (dynamics) of a biomechanical system". Both meet all three rules.

**Does the term cover methods other than finite elements?** Yes. Carniel's definition names mechanical behaviour under load and no numerical method. OpenSim models are multibody dynamics, and Seth et al. call that system biomechanical.

**NAMO comparison.** <i class="fa-solid fa-circle-xmark"></i> Narrower than usage. Requiring continuum mechanics solved by finite elements on an anatomical mesh excludes rigid-body and lumped-parameter musculoskeletal models. MAMO:0000034 resolves to finite element spatial model, which is why "related" is the correct mapping strength.

### DigitalTwin

Three defining sources, all CC BY, all three rules met, quoted in finding 3. Founding paper Glaessgen and Stargel 2012, which does define the term. <i class="fa-solid fa-circle-xmark"></i> NAMO is wrong on "real-time" and wrong on "biological systems" where usage requires one individual.

### KineticModel

Defining sources quoted in finding 1: Bekiaris and Klamt 2026 (CC BY-NC, all three rules), Cook et al. 2026 (CC BY, all three rules), Machado et al. 2011 (CC BY 2.0, all three rules for the ODE formalism). Founding paper Hodgkin and Huxley 1952, which uses "model" without defining it.

**Other names.** "ODE model" is narrower: NAMO's own description admits stochastic kinetic formulations, which are not ODE models. "Reaction network model" is narrower in a different way, requiring the state variables to be reacting species. "Dynamical model" is broader, covering any model with time evolution including an asynchronously updated logical model. "Mechanistic model" is broader still and is an axis rather than a kind. None is an exact synonym.

**Vocabularies.** MAMO:0000046 and MAMO:0000047, narrow mappings, both without definitions.

**NAMO comparison.** <i class="fa-solid fa-circle-check"></i> Agrees with usage and is more explicit than any single source found, because it names state variables, rate equations and the inclusion of stochastic formulations. NAMO's see-also doi 10.15252/msb.20199110 (SBML Level 3) never defines a kinetic model and should stay a see-also.

### LogicalModel

**Defining sources.** (1) Abou-Jaoudé et al. 2016, doi 10.3389/fgene.2016.00094, [PMID: 27303434](https://pubmed.ncbi.nlm.nih.gov/27303434/), PMC4885885, CC BY, Introduction, EXACT: "Briefly, in a logical model, each component is associated with a discrete variable, which is a logical (often Boolean i.e., binary) abstraction of its level of activity (or concentration)." (2) Schwab et al. 2020, doi 10.1016/j.csbj.2020.03.001, [PMID: 32257043](https://pubmed.ncbi.nlm.nih.gov/32257043/), PMC7096748, CC BY, abstract, EXACT: "Boolean network models are one of the simplest models to study complex dynamic behavior in biological systems." (3) Le Novère 2015, EXACT, for the contrast with kinetic models, usable as evidence but not citable under rule 3: "Logic models are characterized by the assignment of new values to model variables on the basis of the result of logical statements" and "Logic models are most often used in conjunction with qualitative variables that are represented by a few discrete integers. In most variants, time is not represented in the model or during its simulation."

**Does the SBML-qual paper define logical models?** No. Chaouiya et al. 2013, doi 10.1186/1752-0509-7-135, PMC3892043, CC BY, is an exchange-format paper, and mining it returned only usage, EXACT: "Because the building blocks of qualitative models are fundamentally different from species and reactions used in (core) SBML models, previous attempts to represent logical models in SBML led to a distorted use of the standard." Cite it for the format and Abou-Jaoudé for the definition.

**Founding paper.** Kauffman 1969, not retrievable, so whether it uses "Boolean" is unknown.

**NAMO comparison.** <i class="fa-solid fa-circle-check"></i> Agrees, including multi-valued models, which "often Boolean" licenses. Probabilistic Boolean models are in NAMO's description and in neither defining source, so they need their own citation.

### MLModel

**Defining sources.** (1) EMA reflection paper EMA/CHMP/CVMP/83833/2023 (9 September 2024), glossary p. 13, PDF-extract: "Model Mathematical algorithms with parameters (weights) arranged in an architecture that allows learning of patterns (features) from training data", with a companion entry making machine learning the process that optimises those parameters. Free to download, "Reproduction is authorised provided the source is acknowledged", so rules 1 and 2 fully and rule 3 as free access only. (2) Wornow et al. 2023, doi 10.1038/s41746-023-00879-8, [PMID: 37516790](https://pubmed.ncbi.nlm.nih.gov/37516790/), PMC10387101, CC BY, EXACT up to the trailing citation marker: "A foundation model (FM) is a type of machine learning model that has been pre-trained on large amounts of unlabeled data and can be adapted to a broad range of downstream tasks". All three rules, for the subtype.

**Are machine learning and AI models one kind?** One, in biomedical usage. The EMA glossary has a single Model entry. Hartung 2023, doi 10.3389/frai.2023.1269932, PMC10616238, CC BY, PDF-extract: "AI, a.k.a. machine learning, has become exceptionally disruptive due to synergies between computational power growth, the accumulation of 'big' data, and machine learning optimization." The one source that separates them does so legally: Regulation (EU) 2024/1689, Recital 97, "Although AI models are essential components of AI systems, they do not constitute AI systems on their own.", with general-purpose AI model as a distinct category in Article 3(63).

**NAMO comparison.** <i class="fa-solid fa-circle-check"></i> Agrees. Foundation models and LLMs belong under it as subtypes defined by training regime and reuse. The AI Act's model/system distinction matches NAMO's own position that a model is a representation and not software.

### MetabolicModel

**Defining source.** Gu et al. 2019, doi 10.1186/s13059-019-1730-3, [PMID: 31196170](https://pubmed.ncbi.nlm.nih.gov/31196170/), PMC6567666, CC BY, abstract, EXACT: "Genome-scale metabolic models (GEMs) computationally describe gene-protein-reaction associations for entire metabolic genes in an organism, and can be simulated to predict metabolic fluxes for various systems-level metabolic studies." All three rules, for the genome-scale subtype.

The contrast class is now quotable from both directions: Bekiaris and Klamt define COBRA against kinetic models in one paragraph, and Machado et al. 2011 give the rationale, EXACT: "Assuming that cells rapidly reach a steady-state, these models overcome the limitations in lack of experimental data for parameter estimation inherent in fully detailed dynamic models." No source defines the general term "metabolic model", and MAMO has no metabolic model class.

**Founding paper.** Edwards and Palsson 2000, which defines its own coinage and not the kind (finding 5).

**NAMO comparison.** <i class="fa-solid fa-circle-xmark"></i> Unfinished, and its example is wrong in type: the Virtual Physiological Human is a research initiative, not a model, and should be removed. Either rename the class `GenomeScaleMetabolicModel` and cite Gu et al., or keep a subject-matter class that covers constraint-based, kinetic and whole-body metabolic models and accept the overlap with `KineticModel`.

### MolecularModel

**Defining sources.** (1) Agoni et al. 2025, doi 10.3390/biom15040524, [PMID: 40305228](https://pubmed.ncbi.nlm.nih.gov/40305228/), PMC12025251, CC BY, Introduction, EXACT up to the trailing citation bracket: "Molecular modelling techniques are a group of computational approaches that can be used to understand the complex relationships between the molecular structure and function of small molecules and biological macromolecules"; section 3.1, EXACT up to the bracket: "Homology modelling is a technique that enables the prediction of the 3D structure of any given peptide, under the assumption that peptides with similar sequences will fold in similar ways". (2) Pinzi and Rastelli 2019, doi 10.3390/ijms20184331, [PMID: 31487867](https://pubmed.ncbi.nlm.nih.gov/31487867/), PMC6769923, CC BY, abstract, EXACT: "Molecular docking is an established in silico structure-based method widely used in drug discovery." Both meet all three rules.

**Is there one umbrella term for homology modelling, docking and MD?** Yes, molecular modelling, named as a group in the Agoni sentence.

**NAMO comparison.** <i class="fa-solid fa-circle-check"></i> Agrees, and the contrast with `QSARModel` matches the literature. One caution: the community calls docking and homology modelling techniques, and the model is what they produce, so subclasses should be named as the representation and not as the method.

### PBPKModel

Defining sources and the synonymy ruling in finding 4. Jones and Rowland-Yeo 2013 supplies the peer-reviewed open-access definition, EXACT: "PBPK models are constructed using a series of differential equations that are parameterized with known physiological variables and represent a quantitative mechanistic framework by which the absorption, distribution, metabolism, and excretion (ADME) of new drugs can be described." and the boundary against classical compartmental PK, EXACT: "Although PBPK models are built using a similar mathematical framework, they are parameterized using known physiology and consist of a larger number of compartments which correspond to the different organs or tissues in the body."

**NAMO comparison.** <i class="fa-solid fa-circle-xmark"></i> Narrower than usage, because restricting the class to drugs excludes the chemicals, cosmetics ingredients and pesticides that OECD GD 331 governs.

### QSARModel

Defining sources in finding 2. <i class="fa-solid fa-circle-check"></i> NAMO's wording agrees with the OECD definition and should name the two sibling terms, SAR and QSPR, because regulatory submissions use them with precise, different meanings.

---

## Mechanistic model: how the kinds relate, as the sources draw them

The collected definitions support a small number of structural claims, each resting on a quoted sentence rather than on intuition. Three carry the structure. `PBPKModel` is a subclass of `KineticModel`, because its defining sentences add a restriction (anatomical compartments, measured physiology) to a shared mathematical form that Bekiaris and Klamt state independently. `DigitalTwin` is not a sibling of the mechanistic kinds: Corral-Acero's definition places "mechanistic and statistical models" inside the twin, so it constrains the relation between model and subject and leaves the mathematics free. `QSARModel` and `MLModel` overlap, because one is defined by what the relation holds between and the other by how its parameters are obtained, and a random-forest QSAR satisfies both definitions at once.

```dot
digraph namo {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "InSilicoModel" -> "KineticModel";
  "InSilicoModel" -> "LogicalModel";
  "InSilicoModel" -> "AgentBasedModel";
  "InSilicoModel" -> "BiomechanicalModel";
  "InSilicoModel" -> "MolecularModel";
  "InSilicoModel" -> "MLModel";
  "InSilicoModel" -> "Rule-based\nbiochemical";
  "InSilicoModel" -> "Bayesian\nnetwork";
  "InSilicoModel" -> "CFD of\nphysiology";
  "KineticModel" -> "PBPKModel";
  "KineticModel" -> "Classical\ncompartmental PK";
  "MLModel" -> "Foundation model\nLLM";
  "MLModel" -> "QSARModel" [style=dashed, label="overlap"];
  "KineticModel" -> "MetabolicModel" [style=dashed, label="overlap"];
  "MetabolicModel" -> "Genome-scale\nconstraint-based";
  "QSARModel" -> "Expert-rule system\nstructural alerts";
  "DigitalTwin" -> "KineticModel" [style=dashed, label="individualises"];
  "DigitalTwin" -> "BiomechanicalModel" [style=dashed, label="individualises"];
  "DigitalTwin" -> "MLModel" [style=dashed, label="individualises"];
  "qAOP" -> "KineticModel" [style=dashed, label="assembles"];
  "qAOP" -> "Bayesian\nnetwork" [style=dashed, label="assembles"];
}
```

{{figure:plot_3.png|caption=Subclass and overlap relations supported by the collected defining sentences. PBPK and classical compartmental PK sit under KineticModel, MetabolicModel overlaps KineticModel, QSARModel overlaps MLModel, and DigitalTwin cross-cuts every mechanistic kind by individualising it.}}

### Table of kinds

<i class="fa-solid fa-table"></i>

| NAMO class | Defining source | DOI or document | Open access | Year | Rules met | Founding paper | Founding year | NAMO wording |
|---|---|---|---|---|---|---|---|---|
| AgentBasedModel | PLoS Comput Biol (PMC13641708) | 10.1371/journal.pcbi.1014801 | yes, cc by | 2026 | 1,2,3 | Celada and Seiden, defines nothing | 1992 | agrees; "usually cells" narrower |
| BiomechanicalModel | Carniel et al. | 10.3390/bioengineering7020048 | yes, cc by | 2020 | 1,2,3 | not established | - | narrower (finite element only) |
| DigitalTwin | Corral-Acero et al. | 10.1093/eurheartj/ehaa159 | yes, cc by | 2020 | 1,2,3 | Glaessgen and Stargel, defines the term | 2012 | wrong (real-time; system not individual) |
| KineticModel | Bekiaris and Klamt | 10.1126/sciadv.aeb3022 | yes, cc by-nc | 2026 | 1,2,3 | Hodgkin and Huxley, defines nothing | 1952 | agrees |
| LogicalModel | Abou-Jaoudé et al. | 10.3389/fgene.2016.00094 | yes, cc by | 2016 | 1,2,3 | Kauffman, not retrievable | 1969 | agrees |
| MLModel | EMA reflection paper glossary | EMA/CHMP/CVMP/83833/2023 | free, no open licence | 2024 | 1,2 | not established | - | agrees |
| MetabolicModel | Gu et al. (genome-scale only) | 10.1186/s13059-019-1730-3 | yes, cc by | 2019 | 1,2,3 | Edwards and Palsson, defines its own coinage | 2000 | unfinished; example is an initiative |
| MolecularModel | Agoni et al. | 10.3390/biom15040524 | yes, cc by | 2025 | 1,2,3 | McCammon et al., abstract only | 1977 | agrees |
| PBPKModel | OECD GD 331; Jones and Rowland-Yeo | 10.1787/d0de241f-en; 10.1038/psp.2013.41 | free; yes | 2021; 2013 | 1,2,3 | Teorell, not retrievable | 1937 | narrower (drugs only) |
| QSARModel | Luechtefeld and Hartung | 10.14573/altex.1710141 | yes, cc by | 2017 | 1,2,3 | Hansch and Fujita, text not retrieved | 1964 | agrees |

### Table of boundaries

<i class="fa-solid fa-table"></i>

| Pair | Where the line falls | Literature agrees? | Quote on each side |
|---|---|---|---|
| Kinetic / PBPK | Not by mathematics but by parameterisation and anatomy | Yes | OECD GD 331: "PBK models are a mathematical representation (based on ordinary differential equations) of biological processes in the body." Jones and Rowland-Yeo: "they are parameterized using known physiology and consist of a larger number of compartments which correspond to the different organs or tissues in the body" |
| Kinetic / Metabolic | Form against subject matter; a metabolic model may be kinetic or constraint-based | Yes, stated in one paragraph | Bekiaris and Klamt: "kinetic models are based on differential equations where the metabolite concentrations are the state variables" against "COBRA, centers around the investigation of steady-state flux distributions in metabolic networks and is based on linear constraints such as mass balances and flux bounds" |
| Kinetic / Logical | Continuous against discrete state, and time represented against time absent | Yes | Abou-Jaoudé et al.: "each component is associated with a discrete variable, which is a logical (often Boolean i.e., binary) abstraction of its level of activity (or concentration)". Le Novère: "In most variants, time is not represented in the model or during its simulation." |
| Kinetic / ABM | Level of specification: rules for individuals against a population-level rate law | Yes | PMC13641708: ABMs are "a bottom-up computational framework for investigating the emergent behavior of cell populations that can arise from rules defining the interactions between individual neighboring cells" |
| QSAR / ML | What the relation is between, against how it is fitted; the classes overlap | Yes | Luechtefeld and Hartung: QSAR describes "quantitative relationships between chemical structures and properties". EMA: parameters "arranged in an architecture that allows learning of patterns (features) from training data". A random-forest QSAR is both |
| QSAR / Molecular | Descriptor-based statistics against a three-dimensional structure | Yes | Pinzi and Rastelli: docking is "an established in silico structure-based method widely used in drug discovery". 3D-QSAR sits on the line and was not resolved here |
| ML / mechanistic | A spectrum, not a partition | Yes | Viceconti et al.: "In silico models can be classified by the amount of data and/or knowledge required. As most models need both to some degree, this leads to a spectrum of models, with the extremes being predominantly data-driven models (such as Artificial Intelligence (AI)) on the one end and predominantly knowledge-driven models (such as physics- based, mechanistic models) on the other." The broken word is a line-break artefact in the source PDF |
| DigitalTwin / mechanistic | Orthogonal: the twin constrains the relation to a subject, not the mathematics | Yes | Corral-Acero et al.: a virtual tool integrating clinical data "for an individual using mechanistic and statistical models" |

### Table of adjacent kinds

<i class="fa-solid fa-table"></i>

| Proposed name | Defining source | Where it would sit in NAMO | Why |
|---|---|---|---|
| Rule-based biochemical model | Harris et al. 2016 (PMC5079481, free, all rights reserved); Machado et al. 2011 (PMC3285092, CC BY 2.0) | Subclass of InSilicoModel on the mathematical-form axis | "a rule-based model defines only the reactive motifs within macromolecular complexes and the interactions and modifications that involve those motifs" |
| Bayesian network | Machado et al. 2011 (CC BY 2.0); Spinu et al. 2020 (CC BY 4.0) | Subclass of InSilicoModel; also a qAOP component | "Their nodes represent random variables (discrete or continuous) and the edges represent conditional dependencies, forming a directed acyclic graph." |
| Quantitative AOP | Conolly et al. 2017 (free manuscript); Spinu et al. 2020 (CC BY) | A use of existing kinds, assembled against AOP key events | "A quantitative adverse outcome pathway (qAOP) consists of one or more biologically based, computational models describing key event relationships" |
| QIVIVE / IVIVE | Benschop et al. 2026 (CC BY-NC-ND); Moreau et al. 2024 (CC BY) | Outside InSilicoModel | "the combination of extrapolation steps that are needed to translate results from in vitro methods to quantitative in vivo predictions" |
| Benchmark dose | EFSA Scientific Committee 2022 (CC BY-ND) | Outside InSilicoModel; the fitted dose-response model is a statistical model | "The benchmark dose (BMD) is a dose level, estimated from the fitted dose–response curve" |
| Dose-response model | No one-sentence definition in EFSA 2022; specified component by component | Subclass of InSilicoModel on the statistical-model axis | "The statistical model is defined by the following components: the distribution of the response at a specified dose level" |
| Genome-scale and constraint-based models | Gu et al. 2019 (CC BY); Bekiaris and Klamt 2026 (CC BY-NC) | Under MetabolicModel, or as a form class that MetabolicModel cross-cuts | The one metabolic subtype with a clean definition, with the contrast class defined alongside it |
| Classical compartmental PK | Jones and Rowland-Yeo 2013, section "Different PK Model Types" | Sibling of PBPKModel under KineticModel | Defined by contrast with PBPK: same mathematics, compartments not anatomical |
| QSP and QST | None. Nijsen et al. 2018, doi 10.1002/psp4.12282, PMC5869550, CC BY-NC-ND, EXACT: "for the majority of respondents a clear definition of QSP is lacking, indicating the need for a general consensus and alignment in terminology" | Not a class; a usage label over kinetic models | The field reports that it has no agreed definition, and its own survey names PBPK and PK/PD as the models in use |
| Read-across | OECD GD 194 section 3.2 p. 27; ECHA RAAF UVCB companion p. 38 (PDF-extract) | Outside InSilicoModel | A technique applied to data, not a representation |
| Defined approaches and IATA | OECD TG 497 para 5 p. 5; OECD GD 329 Chapter 2 p. 15 and Annex A pp. 43-45 (PDF-extract) | Outside InSilicoModel | Fixed data interpretation procedures and assessment approaches that may contain models |
| Rule-based expert systems and structural alerts | OECD GD 69 Chapter 6 para 252 pp. 72-73; structural alert p. 151 (PDF-extract) | Under QSARModel, as the qualitative rule-based case | GD 69 calls a validated (Q)SAR a model and treats expert-rule systems as encodings of structure-activity knowledge |
| Cramer classification scheme | EFSA TTC guidance 2019, doi 10.2903/j.efsa.2019.5708, footnote 2 p. 5 and p. 6 (PDF-extract) | Outside InSilicoModel | Called a classification scheme and a rule base by the body that uses it, never a model |
| CFD of physiology | Morris et al. 2016, doi 10.1136/heartjnl-2015-308044, PMC4717410, CC BY, EXACT: "CFD is a specialist area of mathematics and a branch of fluid mechanics." | New subclass of InSilicoModel, beside BiomechanicalModel | Continuum physics of an organ system with different governing physics from solid mechanics |
| Multiscale and hybrid models | No definitional sentence in 100 open-access abstracts; usage only, for example PMC11933148: "As more elements of the physiology are captured in multiscale models, there is a need to efficiently integrate subsystems." | Qualifiers, not classes | They describe how a model is assembled, not what kind it is |
| Foundation models and LLMs | Wornow et al. 2023 (PMC10387101, CC BY); founding source Bommasani et al. 2021, arXiv:2108.07258, CC BY | Subclass of MLModel | The defining sentence places it under the kind; the EU AI Act's separate category is legal, not ontological |
| TK-TD | No definitional sentence found in 100 open-access abstracts | Under KineticModel, beside PK-PD | Compound term used without definition |

### Answers to the five specific questions

**Is a PBPK model a kind of kinetic model?** Yes. Bekiaris and Klamt define kinetic models as differential equations with concentrations as state variables; OECD GD 331 defines PBK models as a mathematical representation based on ordinary differential equations; Jones and Rowland-Yeo say PBPK uses "a similar mathematical framework" to classical compartmental PK and differs in being parameterised by measured physiology with organ-corresponding compartments. Adding a restriction on structure and parameters to a shared mathematical form is what a subclass does. No source denies the kinship. MAMO's separation is a choice of axis (application) rather than a claim about mathematics.

**Are defined approaches, IATA, rule-based expert systems and the Cramer scheme kinds of in silico model?** Defined approaches and IATA are not models: OECD TG 497 defines a defined approach as a fixed data interpretation procedure, and GD 329 describes IATA as an approach for hazard identification and assessment. The Cramer scheme is not a model: EFSA calls it a classification scheme and its Toxtree implementation a rule base. Expert systems are the half-inside case and belong under `QSARModel` as the qualitative rule-based form, since GD 69 states that a validated (Q)SAR is a model. Read-across belongs with the first group, as a technique. All four quotes here are single PDF extractions and should be re-extracted before use.

**Is a quantitative AOP a kind of model or a use of an existing kind?** A use. Conolly et al. define a qAOP as consisting of one or more computational models, and Spinu et al. report that only two of the three published qAOP types are mathematical models at all. What distinguishes a qAOP is alignment to the key events of an AOP, which is a relation to a knowledge structure and not a property of the mathematics. Place it as an assembly over `KineticModel`, Bayesian networks and empirical response-response functions.

**Which axis does each kind's definition use, and is there a single-axis classification to follow?** Six axes appear across the ten kinds: mathematical form (kinetic, logical), specification level (agent-based), parameterisation and anatomy (PBPK), subject matter or scale (metabolic, molecular, biomechanical), parameter provenance (ML, QSAR), and relation to one individual (digital twin). No single-axis classification was found; a PubMed search for a taxonomy of in silico model types returned no classification paper. The one cross-cutting axis stated as such in a source is Viceconti's data-driven to knowledge-driven spectrum. The practical consequence is that a single-inheritance tree cannot be faithful to usage.

**Which kinds have no open-access source that defines them explicitly?** One: `MLModel`, whose best definition is the EMA glossary, free to read under a reproduction permission. `KineticModel` and `QSARModel` were in this list until the late retrievals and are now out of it. `MetabolicModel` has an open-access definition for the genome-scale subtype only, not for the class as NAMO names it.

---

## Evidence base

<i class="fa-solid fa-book-open"></i> How each source bears on the findings.

| Source | What it supplies | Supports or challenges |
|---|---|---|
| Bekiaris and Klamt 2026, PMC12822651, [PMID: 41564185](https://pubmed.ncbi.nlm.nih.gov/41564185/) | Kinetic model definition and the constraint-based contrast in one paragraph | Supports finding 1; challenges the earlier conclusion that no open-access kinetic definition exists |
| Cook et al. 2026, PMC13132423, [PMID: 42008579](https://pubmed.ncbi.nlm.nih.gov/42008579/) | Kinetic metabolic models as ODE systems describing temporal dynamics | Corroborates finding 1 under a CC BY licence |
| Machado et al. 2011, PMC3285092, [PMID: 22141422](https://pubmed.ncbi.nlm.nih.gov/22141422/) | ODE, constraint-based, rule-based and Bayesian network definitions in one CC BY paper | Supports findings 1 and 9; the single most useful source for the adjacent kinds |
| Le Novère 2015, PMC4604653, [PMID: 25645874](https://pubmed.ncbi.nlm.nih.gov/25645874/) | The kinetic/logical contrast, including time representation | Supports the boundary table; fails rule 3, so it is evidence and not a citation |
| Luechtefeld and Hartung 2017, PMC5848496, [PMID: 29101769](https://pubmed.ncbi.nlm.nih.gov/29101769/) | The open-access QSAR definition | Supports finding 2 |
| Muratov et al. 2020, PMC8008490, [PMID: 32356548](https://pubmed.ncbi.nlm.nih.gov/32356548/) | The sharpest QSAR definition and the SAR contrast | Supports finding 2; fails rule 3 |
| Šícho et al. 2024, PMC11566221, [PMID: 39543652](https://pubmed.ncbi.nlm.nih.gov/39543652/) | QSPR definition | Supports treating QSPR as a sibling term |
| Czub et al. 2022, PMC9319483, [PMID: 35890310](https://pubmed.ncbi.nlm.nih.gov/35890310/) | Attribution of the first QSAR model to Hansch and Fujita | Supports the founding-paper claim without reading the 1964 paper |
| Abou-Jaoudé et al. 2016, PMC4885885, [PMID: 27303434](https://pubmed.ncbi.nlm.nih.gov/27303434/) | The logical model definition | The cleanest single definition in the survey |
| Schwab et al. 2020, PMC7096748, [PMID: 32257043](https://pubmed.ncbi.nlm.nih.gov/32257043/) | Boolean network models as the simplest case | Defines the subtype, not the kind |
| Chaouiya et al. 2013, PMC3892043 | SBML-qual as an exchange format | Challenges the assumption that the format paper defines the kind; it does not |
| Grimm et al. 2020, doi 10.18564/jasss.4259 | ABM and IBM treated as one term; ODD defines nothing | Supports finding 5 and the synonymy answer |
| DeAngelis and Grimm 2014, PMC4047944, [PMID: 24991416](https://pubmed.ncbi.nlm.nih.gov/24991416/) | Individual-based model definition | Ecology, so it fails rule 2 for biomedicine |
| PLoS Comput Biol 2026, PMC13641708 | The biomedical ABM definition | Found by abstract mining after two leading reviews failed rule 3 |
| Gu et al. 2019, PMC6567666, [PMID: 31196170](https://pubmed.ncbi.nlm.nih.gov/31196170/) | Genome-scale metabolic model definition | Supports a narrower class than NAMO names |
| Edwards and Palsson 2000, PMC25862, [PMID: 10805808](https://pubmed.ncbi.nlm.nih.gov/10805808/) | The founding genome-scale paper, which uses none of the modern terms | Supports finding 5 |
| Varma and Palsson 1994, PMC201879, [PMID: 7986045](https://pubmed.ncbi.nlm.nih.gov/7986045/) | Flux balance model characterisation; not itself the founding paper | Challenges the common attribution of FBA's origin to this paper |
| Jones and Rowland-Yeo 2013, PMC3828005, [PMID: 23945604](https://pubmed.ncbi.nlm.nih.gov/23945604/) | PBPK definition, the classical-compartmental boundary, the 1937 attribution | Supports finding 4; carries the citation error in finding 6 |
| OECD GD 331, doi 10.1787/d0de241f-en | PBK definition, PBK/PBPK/PBBK/PBTK synonymy | Supports finding 4; free to read, not openly licensed |
| OECD GD 69 (2007) | SAR, QSAR, QSPR, expert systems, structural alerts | The substantive regulatory QSAR definition |
| Corral-Acero et al. 2020, PMC7774470, [PMID: 32128588](https://pubmed.ncbi.nlm.nih.gov/32128588/) | Digital twin in health care, requiring one individual | Challenges NAMO's "biological systems" |
| Bruynseels et al. 2018, PMC5816748, [PMID: 29487613](https://pubmed.ncbi.nlm.nih.gov/29487613/) | Digital twin in engineering | The sense medicine adapts |
| Katsoulakis et al. 2024, PMC10960047 | Digital twin as a virtual representation | Two further sentences could not be re-verified after three timeouts |
| Viceconti et al. 2023, arXiv:2304.06678 | Individualisation necessary, real time not; the data/knowledge spectrum | Challenges NAMO's "real-time prediction" |
| Glaessgen and Stargel 2012, doi 10.2514/6.2012-1818 | The founding digital twin definition, which does require real-time mirroring | Explains where NAMO's wording came from |
| Wornow et al. 2023, PMC10387101, [PMID: 37516790](https://pubmed.ncbi.nlm.nih.gov/37516790/) | Foundation model as a type of ML model | Places the subtype under the kind in one sentence |
| EMA/CHMP/CVMP/83833/2023 | Glossary definitions of model and machine learning | The only definition available for MLModel; free to read only |
| Carniel et al. 2020, PMC7357080, [PMID: 32486216](https://pubmed.ncbi.nlm.nih.gov/32486216/) | Method-neutral biomechanical model definition | Challenges NAMO's finite-element restriction |
| Seth et al. 2018, PMC6061994, [PMID: 30048444](https://pubmed.ncbi.nlm.nih.gov/30048444/) | A multibody system called biomechanical | Direct evidence against the same restriction |
| Agoni et al. 2025, PMC12025251, [PMID: 40305228](https://pubmed.ncbi.nlm.nih.gov/40305228/) | Molecular modelling as the umbrella; homology modelling | Answers the umbrella-term question |
| Pinzi and Rastelli 2019, PMC6769923, [PMID: 31487867](https://pubmed.ncbi.nlm.nih.gov/31487867/) | Docking as a structure-based method | Gives the QSAR/Molecular boundary |
| Conolly et al. 2017, PMC6134852, [PMID: 28355063](https://pubmed.ncbi.nlm.nih.gov/28355063/) | qAOP as consisting of computational models | Supports finding 7; free manuscript, no CC licence |
| Spinu et al. 2020, PMC7261727, [PMID: 32424443](https://pubmed.ncbi.nlm.nih.gov/32424443/) | The three qAOP types; the OECD definition as reported; Bayesian networks in toxicology | Supports findings 7 and 9 |
| Ankley et al. 2010, [PMID: 20821501](https://pubmed.ncbi.nlm.nih.gov/20821501/) | AOP as a conceptual construct | Confirms the AOP itself is not a model; not open access |
| Benschop et al. 2026, PMC13628674, [PMID: 42825057](https://pubmed.ncbi.nlm.nih.gov/42825057/) | QIVIVE as a combination of extrapolation steps | Supports finding 8 |
| Moreau et al. 2024, PMC11043521, [PMID: 38665213](https://pubmed.ncbi.nlm.nih.gov/38665213/) | QIVIVE using PBPK modelling | Shows IVIVE consuming models rather than being one |
| Harris et al. 2016, PMC5079481, [PMID: 27402907](https://pubmed.ncbi.nlm.nih.gov/27402907/) | Rule-based model definition | Supports finding 9; all rights reserved |
| Chylek et al. 2014, PMC3947470, [PMID: 24123887](https://pubmed.ncbi.nlm.nih.gov/24123887/) | Rule-based model as a set of rules processed by general tools | Supports finding 9; NIH manuscript, no CC licence |
| EFSA Scientific Committee 2022, PMC9593753, [PMID: 36304832](https://pubmed.ncbi.nlm.nih.gov/36304832/) | BMD as a dose level; dose-response model specified componentwise | Supports finding 10 |
| Hodgkin and Huxley 1952, PMC1392413, [PMID: 12991237](https://pubmed.ncbi.nlm.nih.gov/12991237/) | "a model nerve", used without definition | Supports finding 5; text is OCR of a 1952 scan |
| Morris et al. 2016, PMC4717410 | CFD definition | The same paper was the source of the one fabricated quote caught in this survey |
| Nijsen et al. 2018, PMC5869550 | QSP has no agreed definition, on the field's own survey | Places QSP outside the class list |

{{figure:plot_1.png|caption=Per-kind survey state recorded in iteration 2: whether an explicit, open-access, verified definition had been found, and the axis each definition uses. KineticModel and QSARModel appear here as gaps; both were closed later by full-text retrieval through NCBI eutils, so this figure records the state of the search rather than the final result.}}

---

## How the search was done

<i class="fa-solid fa-magnifying-glass"></i> Europe PMC REST `/search` with `resultType=core`, which exposes `license` and `isOpenAccess`, and `/{PMCID}/fullTextXML` for JATS full text. When that endpoint failed, NCBI eutils `efetch.fcgi?db=pmc` returned the same JATS XML and recovered four papers Europe PMC would not serve, including Machado 2011 and Le Novère 2015. EBI OLS4 for MAMO. Bioregistry. PubMed through `search_pubmed`. Delegated agents with web access retrieved the OECD, WHO/IPCS, EFSA, ECHA, EMA, EUR-Lex, NASA NTRS, JASSS and arXiv material, and reached three scanned PMC PDFs through Internet Archive snapshots when `pmc.ncbi.nlm.nih.gov` served a reCAPTCHA page.

Three query families were used. Resolve a named candidate by title and read its open-access fields. Mine a resolved full text for definitional sentences by splitting on sentence boundaries and keeping sentences where the term sits next to a copula and a definitional continuation ("is defined", "is a", "are based", "are mathematical", "are computational"), carrying each candidate's JATS section heading with it. Bulk-mine up to 100 open-access abstracts per term. Phrase search was not used, because Europe PMC tokenises quoted phrases: the query "agent-based model is a" returns 5394 hits.

The decisive methodological lesson is in finding 1. Abstract mining declared "kinetic model" undefined across three separate passes, and full-text retrieval found four definitions. Abstracts define a kind only when the paper is about the kind, so an abstract-level survey systematically reports the most widely used kinds as the least defined ones.

### Quotes rejected by verification

<i class="fa-solid fa-triangle-exclamation"></i> One fabricated, with no anchor anywhere in the source: "CFD-based techniques are used to build complex computer representations (in silico models) of the cardiovascular system in health and disease.", attributed to Morris et al. 2016. The sentence is not in that paper and is not used here.

Three truncated to the exact span because a trailing citation bracket had been included: Carniel et al. 2020, and both Agoni et al. 2025 sentences. The spans in this report stop before " [11,12]", " [1,2]" and " [164,165]".

Two passed only the tag-stripped test, so markup interrupts them and they are not quotable as written: both candidate sentences from Alber et al. 2019 (doi 10.1038/s41746-019-0193-y, PMC6877584) on machine learning against multiscale modelling.

Two held but unverified after three fetch timeouts: the healthcare definition and the bidirectional real-time sentence from Katsoulakis et al. 2024. Only the Background sentence, verified in an earlier pass, is quoted.

### Open-access failures recorded

An et al. 2009 ABM review (PMC3640333), Bonabeau 2002 PNAS (PMC128598), Cherkasov et al. 2014 (PMC4074254), Chylek et al. 2014 (PMC3947470), Muratov et al. 2020 (PMC8008490), Le Novère 2015 (PMC4604653), Vamathevan et al. 2019 (PMC6552674), Harris et al. 2016 (PMC5079481), Conolly et al. 2017 (PMC6134852), Ankley et al. 2010 (no PMCID), Kauffman 1969, Hansch and Fujita 1964, McCammon et al. 1977, Grimm et al. 2006. All are free to read or paywalled without an open licence.

### Could not be retrieved

NASEM 2024 *Foundational Research Gaps and Future Directions for Digital Twins* (HTTP 403), FDA guidance on AI in regulatory decision-making (HTTP 404), Grieves' original white paper, ASME V&V40 (paid standard), Kauffman 1969 (closed, no abstract in any index), Teorell 1937 (not digitised; DiVA behind a bot challenge), Hansch and Fujita 1964 body text, Chang et al. 2022, the OECD 2016 IATA guidance.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The regulatory and standards documents carry much of the definitional load for PBPK, QSAR, defined approaches, expert systems and machine learning, and none is in Europe PMC. Those quotes rest on one PDF extraction rather than on the two-test verification used for the journal literature. Re-extract them from the source PDFs before putting them in an ontology.

Two of the three sources for the kinds the brief most cares about regulatorily (OECD GD 331 for PBK, OECD GD 69 for QSAR, EMA for ML) are free to read without an open licence. If NAMO's rule 3 is strict, `MLModel` has no citable definition and `PBPKModel` and `QSARModel` must lean on their journal sources instead.

Three of the best definitions found for adjacent kinds (Muratov 2020 for QSAR, Harris 2016 and Chylek 2014 for rule-based models, Conolly 2017 for qAOP) are free-to-read PMC manuscripts with all-rights-reserved or text-mining-only notices. The open-access alternatives are looser.

The Hodgkin and Huxley text is OCR of a 1952 scan and contains recognition errors elsewhere in the document; the quoted sentences are clean in the OCR output but are OCR, not publisher-supplied text. The Teorell 1937 citation rests on catalogue records that could not be fetched directly, and the two companion papers are not digitised. Kauffman 1969 could not be read at all, so the association of that paper with the term "Boolean network" is unverified here.

Non-English sources were not searched. The abstract-mining passes cover only the first 100 open-access hits per term. 3D-QSAR sits on the QSAR/Molecular line and was not resolved. Probabilistic Boolean models are in NAMO's `LogicalModel` description and in neither of its defining sources. No definition of plain SAR, as distinct from QSAR, was found in any open-access source. No one-sentence definition of "dose-response model" exists in EFSA 2022.

---

## Proposed follow-up actions

<i class="fa-solid fa-arrow-right"></i> Fix the three wrong or narrow descriptions first, because they change what the classes mean. Rewrite `DigitalTwin` to require one individual and that individual's own data, and drop "real-time". Rewrite `BiomechanicalModel` to be method-neutral, with finite element and multibody as subtypes. Rewrite `PBPKModel` to cover any chemical, and record PBK, PBTK and PBBK as exact synonyms on the OECD GD 331 ruling.

<i class="fa-solid fa-arrow-right"></i> Attach the newly found definitions: Bekiaris and Klamt 2026 to `KineticModel`, Luechtefeld and Hartung 2017 to `QSARModel`, with Muratov 2020 recorded as the sharper but non-open alternative.

<i class="fa-solid fa-arrow-right"></i> Decide what `MetabolicModel` is for. Either rename it `GenomeScaleMetabolicModel` and cite Gu et al. 2019, or keep the subject-matter class, state that it covers constraint-based, kinetic and whole-body metabolic models, and accept the overlap with `KineticModel`. Remove the Virtual Physiological Human example either way.

<i class="fa-solid fa-flask"></i> Add four adjacent classes with the definitions now in hand: rule-based biochemical model, Bayesian network, CFD of physiology, and classical compartmental PK. Add qAOP as an assembly relation rather than a class, and record IVIVE, read-across, defined approaches, IATA and the Cramer scheme as procedures outside `InSilicoModel`.

<i class="fa-solid fa-flask"></i> Resolve the `MLModel` licence problem by looking for a CC-licensed definition of "machine learning model" in a biomedical venue, and record the EMA glossary as the regulatory anchor with its reproduction permission stated.

<i class="fa-solid fa-arrow-right"></i> Re-extract every regulatory quote from its source PDF with a second, independent extraction, and record page and paragraph for each. Correct the Teorell citation on NAMO's `PBPKModel` to the Archives Internationales papers rather than the J Gen Physiol paper that Jones and Rowland-Yeo cite by mistake.

<i class="fa-solid fa-lightbulb"></i> Restructure NAMO along the six axes the definitions use instead of one tree, and allow multiple classification, so that a random-forest QSAR can be both `QSARModel` and `MLModel` and a personalised cardiac model can be both `BiomechanicalModel` and `DigitalTwin`. Keep the MAMO mappings, since all six resolve correctly, and supply the definitions MAMO lacks rather than inheriting its parentage.


## Artifacts

- [OpenScientist final report](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist PMC5079481](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_PMC5079481.html)
- [OpenScientist PMC6134852](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_PMC6134852.html)
- [OpenScientist chylek](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_chylek.html)
- [OpenScientist machado](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_machado.html)
- [OpenScientist machado pmc](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_ont_machado_pmc.html)
- [OpenScientist plot 1](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist test](in-silico-model-kinds-survey-deep-research-openscientist_artifacts/provenance_test.json)

## Citations

1. PMID:41564185
2. PMID:42008579
3. PMID:22141422
4. PMID:25645874
5. PMID:29101769
6. PMID:32356548
7. PMID:39543652
8. PMID:32128588
9. PMID:29487613
10. PMID:12991237
11. PMID:10805808
12. PMID:7986045
13. PMID:1575893
14. PMID:5803332
15. PMID:35890310
16. PMID:23945604
17. PMID:19873036
18. PMID:28355063
19. PMID:32424443
20. PMID:20821501
21. PMID:42825057
22. PMID:38665213
23. PMID:27402907
24. PMID:24123887
25. PMID:36304832
26. PMID:24991416
27. PMID:32486216
28. PMID:30048444
29. PMID:27303434
30. PMID:32257043
31. PMID:37516790
32. PMID:31196170
33. PMID:40305228
34. PMID:31487867