# Essential Reading List for EMBO Conference 2025

**Prepared for:** Vishal Bharti, CSIR-IGIB  
**Conference:** EMBO India Lecture Course - Structure, Function, and Quality Control of Proteins in Cell Organelles  
**Date:** November 10-14, 2025  

---

## 📚 Core Papers - Must Read Before Conference

### 1. Protein Language Model Foundations

#### **ESM-2: Your Model**
**Lin, Z., Akin, H., Rao, R., Hie, B., Zhu, Z., Lu, W., ... & Rives, A. (2023)**  
*Evolutionary-scale prediction of atomic-level protein structure with a language model*  
Science, 379(6637), 1123-1130.  
**Why Critical:** This is THE paper for ESM-2, the model you used. Understand the architecture, training, and capabilities.

#### **ESM-1b: Foundation Paper**
**Rives, A., Meier, J., Sercu, T., Goyal, S., Lin, Z., Liu, J., ... & Fergus, R. (2021)**  
*Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences*  
Proceedings of the National Academy of Sciences, 118(15), e2016239118.  
**Why Critical:** Establishes the foundation of protein language models. Shows zero-shot learning capabilities.

#### **Alternative PLMs for Context**
**Elnaggar, A., Heinzinger, M., Dallago, C., Rehawi, G., Wang, Y., Jones, L., ... & Rost, B. (2021)**  
*ProtTrans: Toward Understanding the Language of Life Through Self-Supervised Learning*  
IEEE Transactions on Pattern Analysis and Machine Intelligence, 44(10), 7112-7127.  
**Why Critical:** Compare your approach with BERT-based protein models. Good for discussion points.

---

### 2. Mitochondrial Biology & Protein Targeting

#### **Comprehensive Review - Start Here**
**Pfanner, N., Warscheid, B., & Wiedemann, N. (2019)**  
*Mitochondrial proteins: from biogenesis to functional networks*  
Nature Reviews Molecular Cell Biology, 20(5), 267-284.  
**Why Critical:** Modern overview of everything mitochondrial. Your biological foundation.

#### **Your Data Source**
**Rath, S., Sharma, R., Gupta, R., Ast, T., Chan, C., Durham, T. J., ... & Mootha, V. K. (2021)**  
*MitoCarta3.0: an updated mitochondrial proteome now with sub-organelle localization and pathway annotations*  
Nucleic Acids Research, 49(D1), D1541-D1547.  
**Why Critical:** Database you reference. Understand how proteins are categorized.

#### **Intermembrane Space - Your Key Finding**
**Backes, S., & Herrmann, J. M. (2017)**  
*Protein translocation into the intermembrane space and matrix of mitochondria: mechanisms and driving forces*  
Frontiers in Molecular Biosciences, 4, 83.  
**Why Critical:** Directly relevant to your tightest clustering finding (IMS proteins).

---

### 3. PLMs for Subcellular Localization

#### **State-of-the-Art Comparison**
**Thumuluri, V., Almagro Armenteros, J. J., Johansen, A. R., Nielsen, H., & Winther, O. (2022)**  
*DeepLoc 2.0: multi-label subcellular localization prediction using protein language models*  
Nucleic Acids Research, 50(W1), W228-W234.  
**Why Critical:** Recent work combining PLMs with localization - directly comparable to your approach.

#### **Traditional Deep Learning Baseline**
**Almagro Armenteros, J. J., Sønderby, C. K., Sønderby, S. K., Nielsen, H., & Winther, O. (2017)**  
*DeepLoc: prediction of protein subcellular localization using deep learning*  
Bioinformatics, 33(21), 3387-3395.  
**Why Critical:** Non-PLM approach for comparison. Shows evolution of field.

---

### 4. Methods You Used

#### **UMAP - Your Primary Visualization**
**McInnes, L., Healy, J., & Melville, J. (2018)**  
*UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction*  
arXiv preprint arXiv:1802.03426.  
**Why Critical:** Understand the math behind your visualization method.

#### **Clustering Validation**
**Rousseeuw, P. J. (1987)**  
*Silhouettes: a graphical aid to the interpretation and validation of cluster analysis*  
Journal of Computational and Applied Mathematics, 20, 53-65.  
**Why Critical:** Classic paper for your silhouette coefficient metric.

---

## 📖 Quick Review Papers (If Short on Time)

### Start with These Three:

1. **Pfanner et al. (2019)** - Mitochondrial biology overview (30 min read)
2. **Lin et al. (2023)** - ESM-2 paper (45 min read)
3. **Thumuluri et al. (2022)** - PLMs for localization (20 min read)

---

## 💡 Papers for Specific Conference Scenarios

### If Asked About Zero-Shot vs Fine-Tuning:
**Bepler, T., & Berger, B. (2021)**  
*Learning the protein language: Evolution, structure, and function*  
Cell Systems, 12(6), 654-669.  
Shows when zero-shot works well.

### If Asked About Interpretability:
**Vig, J., Madani, A., Varshney, L. R., Xiong, C., Socher, R., & Rajani, N. F. (2021)**  
*BERTology meets biology: Interpreting attention in protein language models*  
arXiv preprint arXiv:2006.15222.  
Attention analysis in PLMs.

### If Asked About Clinical Applications:
**Marquet, C., Heinzinger, M., Olenyi, T., Dallago, C., Erckert, K., Bernhofer, M., ... & Rost, B. (2022)**  
*Embeddings from protein language models predict conservation and variant effects*  
Human Genetics, 141(10), 1629-1647.  
Disease variant prediction using PLMs.

---

## 🎯 Conference Preparation Strategy

### Week 1 (Priority Reading)
- [ ] Pfanner et al. (2019) - Mitochondrial overview
- [ ] Lin et al. (2023) - ESM-2 paper
- [ ] Rath et al. (2021) - MitoCarta database

### Week 2 (Comparison & Context)
- [ ] Thumuluri et al. (2022) - DeepLoc 2.0
- [ ] Backes & Herrmann (2017) - IMS proteins
- [ ] McInnes et al. (2018) - UMAP

### Week 3 (Deep Dive)
- [ ] Rives et al. (2021) - ESM-1b foundation
- [ ] Elnaggar et al. (2021) - ProtTrans
- [ ] Rousseeuw (1987) - Silhouettes

### Conference Week (Quick Reviews)
- Review your own results
- Re-read abstracts of all papers
- Practice explaining your findings

---

## 📝 Key Talking Points from Literature

### From ESM Papers:
- "Zero-shot learning emerges from scale" - Validates your approach
- "Embeddings capture functional relationships" - Supports your clustering

### From Mitochondrial Papers:
- "IMS proteins highly conserved for electron transport" - Explains your d=2.48
- "Membrane proteins diverse in function" - Explains your d>4.0

### From Methods Papers:
- "UMAP preserves local structure" - Why you see tight IMS clustering
- "Silhouette coefficient robust for small samples" - Defends your metric choice

---

## 🔗 Additional Resources

### Databases to Explore:
- **UniProt:** https://www.uniprot.org/ (Your protein source)
- **MitoCarta:** https://www.broadinstitute.org/mitocarta (Reference database)
- **Human Protein Atlas:** https://www.proteinatlas.org/ (Subcellular locations)

### Tools to Understand:
- **ESM GitHub:** https://github.com/facebookresearch/esm
- **UMAP Documentation:** https://umap-learn.readthedocs.io/

### Review Articles for Background:
- Friedman & Nunnari (2014) - Mitochondrial form and function
- Jumper et al. (2021) - AlphaFold paper (for PLM context)

---

## 📌 One-Page Conference Cheat Sheet

### Your Key Results:
- **20 proteins**, 4 compartments
- **ESM-2 T30** (150M params, 640D embeddings)
- **IMS tightest** (d=2.48) → conserved function
- **Membranes diverse** (d>4.0) → varied roles
- **Zero-shot works** → no fine-tuning needed

### Your Innovation:
- Adaptive model selection for limited resources
- Zero-shot PLM for organelle biology
- Biological validation of clustering patterns

### Your Message:
"PLMs capture targeting signals without training, making advanced ML accessible for cell biology"

---

**Document prepared:** September 4, 2025  
**For:** EMBO Conference November 2025  
**Status:** Complete Reading List

---

*Remember: You don't need to memorize everything. Focus on understanding the key concepts and how your work fits into the broader field.*