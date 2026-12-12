---
reference_id: DOI:10.1186/s12859-026-06719-2
extractor_version: 1
title: Enhancing QSAR-based prediction of acetylcholinesterase inhibitors via RA-SMOGN data augmentation and explainable machine learning
authors:
- Ingy Ghanem
- Sarah M. Ayyad
- Khaled M. Fouad
- Mahmoud M. Saafan
journal: BMC Bioinformatics
year: '2026'
doi: 10.1186/s12859-026-06719-2
content_type: abstract_only
is_preprint: false
---

# Enhancing QSAR-based prediction of acetylcholinesterase inhibitors via RA-SMOGN data augmentation and explainable machine learning
**Authors:** Ingy Ghanem, Sarah M. Ayyad, Khaled M. Fouad, Mahmoud M. Saafan
**Journal:** BMC Bioinformatics (2026)
**DOI:** [10.1186/s12859-026-06719-2](https://doi.org/10.1186/s12859-026-06719-2)

## Content

Abstract

One of the critical therapeutic targets for symptomatic therapy is acetylcholinesterase (AChE), and the discovery of potent inhibitors is a high priority. The Quantitative Structure-Activity Relationship (QSAR) model is a helpful computational tool to estimate bioactivity of compounds. But regression-type QSAR models are frequently plagued by distribution of activities, descriptor over-representation and restricted predictive power. To address these issues, this study introduces a new regression-aware data augmentation system using a Residual Adaptive Synthetic Minority Over-Sampling Technique with Gaussian Noise (RA-SMOGN), which is incorporated into a machine learning-based QSAR workflow and evaluated to enhance the predictive ability of pIC₅₀ activity for AChE inhibitors, outperforming traditional models in terms of accuracy and robustness despite simplifying algorithmic complexity. The methodology involves systematic data curation, normalization, reduction of features analysis of chemical space, and training of various multiple regression models such as Random Forest, Support Vector Regression, XGBoost, K-Nearest Neighbor, and ensemble models. Additionally, the study introduces a regression specific augmentation paradigm for the prediction of continuous bioactivities, that includes distribution aware preprocessing of data and chemically informed QSAR modeling. It systematically lays out solid data with evidence that data-level balancing approaches can be more effective than just adding more model complexity. The proposed augmentation technique proved to be effective towards regression imbalance, thus improving the robustness and predictive generalization of the model. The model with augmented variables performed very well, with high R² values (R² > 0.91), low RMSE and MAE values compared with the baseline models. Notably, efficient handling of the skewed bioactivity distributions also had a significant impact on performance than the algorithmic complexity itself. Additionally, Explainable AI techniques, specifically SHAP analysis, were integrated to interpret the model’s predictions and identify key molecular descriptors governing AChE inhibition. This approach enhances the reliability of drug discovery pipelines driven by AI, lowers experimental expenses, and speeds up the virtual screening of AChE inhibitors for Alzheimer’s therapies.

Clinical trial number: Not applicable.