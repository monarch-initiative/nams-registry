---
reference_id: DOI:10.1186/s13321-024-00908-y
extractor_version: 1
title: "QSPRpred: a Flexible Open-Source Quantitative Structure-Property Relationship Modelling Tool"
authors:
- Helle W. van den Maagdenberg
- Martin Šícho
- David Alencar Araripe
- Sohvi Luukkonen
- Linde Schoenmaker
- Michiel Jespers
- Olivier J. M. Béquignon
- Marina Gorostiola González
- Remco L. van den Broek
- Andrius Bernatavicius
- J. G. Coen van Hasselt
- Piet. H. van der Graaf
- Gerard J. P. van Westen
journal: Journal of Cheminformatics
year: '2024'
doi: 10.1186/s13321-024-00908-y
content_type: abstract_only
is_preprint: false
---

# QSPRpred: a Flexible Open-Source Quantitative Structure-Property Relationship Modelling Tool
**Authors:** Helle W. van den Maagdenberg, Martin Šícho, David Alencar Araripe, Sohvi Luukkonen, Linde Schoenmaker, Michiel Jespers, Olivier J. M. Béquignon, Marina Gorostiola González, Remco L. van den Broek, Andrius Bernatavicius, J. G. Coen van Hasselt, Piet. H. van der Graaf, Gerard J. P. van Westen
**Journal:** Journal of Cheminformatics (2024)
**DOI:** [10.1186/s13321-024-00908-y](https://doi.org/10.1186/s13321-024-00908-y)

## Content

Abstract

Building reliable and robust quantitative structure–property relationship (QSPR) models is a challenging task. First, the experimental data needs to be obtained, analyzed and curated. Second, the number of available methods is continuously growing and evaluating different algorithms and methodologies can be arduous. Finally, the last hurdle that researchers face is to ensure the reproducibility of their models and facilitate their transferability into practice. In this work, we introduce QSPRpred, a toolkit for analysis of bioactivity data sets and QSPR modelling, which attempts to address the aforementioned challenges. QSPRpred’s modular Python API enables users to intuitively describe different parts of a modelling workflow using a plethora of pre-implemented components, but also integrates customized implementations in a “plug-and-play” manner. QSPRpred data sets and models are directly serializable, which means they can be readily reproduced and put into operation after training as the models are saved with all required data pre-processing steps to make predictions on new compounds directly from SMILES strings. The general-purpose character of QSPRpred is also demonstrated by inclusion of support for multi-task and proteochemometric modelling. The package is extensively documented and comes with a large collection of tutorials to help new users. In this paper, we describe all of QSPRpred’s functionalities and also conduct a small benchmarking case study to illustrate how different components can be leveraged to compare a diverse set of models. QSPRpred is fully open-source and available at https://github.com/CDDLeiden/QSPRpred .

Scientific Contribution

QSPRpred aims to provide a complex, but comprehensive Python API to conduct all tasks encountered in QSPR modelling from data preparation and analysis to model creation and model deployment. In contrast to similar packages, QSPRpred offers a wider and more exhaustive range of capabilities and integrations with many popular packages that also go beyond QSPR modelling. A significant contribution of QSPRpred is also in its automated and highly standardized serialization scheme, which significantly improves reproducibility and transferability of models.