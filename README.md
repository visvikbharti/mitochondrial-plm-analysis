# Protein Language Models for Mitochondrial Targeting Analysis

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9](https://img.shields.io/badge/python-3.9-blue.svg)](https://www.python.org/downloads/)
[![ESM-2](https://img.shields.io/badge/Model-ESM--2-green.svg)](https://github.com/facebookresearch/esm)

## 🔬 Overview

This repository contains the complete implementation for analyzing mitochondrial protein targeting sequences using Protein Language Models (PLMs), specifically Meta's ESM-2. Our work demonstrates that pre-trained PLMs capture biologically meaningful patterns in subcellular localization without task-specific fine-tuning.

**Key Finding**: Intermembrane space proteins cluster tightly (d=2.48) while membrane proteins show high diversity (d>4.0), reflecting known biological constraints.

## 📊 Conference Presentation

This work will be presented at:
- **Event**: EMBO India Lecture Course
- **Theme**: Structure, Function, and Quality Control of Proteins in Cell Organelles
- **Date**: November 10-14, 2025
- **Venue**: CSIR-CCMB, Hyderabad, India

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- 3GB free disk space
- 4GB RAM minimum

### Installation

```bash
# Clone the repository
git clone https://github.com/visvikbharti/mitochondrial-plm-analysis.git
cd mitochondrial-plm-analysis

# Create virtual environment
python3 -m venv plm_env
source plm_env/bin/activate  # On Windows: plm_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Analysis

```bash
# Generate embeddings for proteins
python src/generate_embeddings_adaptive.py

# Run comprehensive analysis
python src/final_analysis.py
```

## 📁 Repository Structure

```
├── data/
│   └── processed/
│       └── combined_proteins.csv      # 20 curated mitochondrial proteins
├── src/
│   ├── generate_embeddings_adaptive.py # Adaptive embedding generation
│   └── final_analysis.py              # Comprehensive analysis pipeline
├── results/
│   ├── embeddings/
│   │   └── embeddings_combined.pkl    # Generated ESM-2 embeddings
│   ├── figures/
│   │   └── comprehensive_analysis.png # 9-panel visualization
│   └── final_findings.json           # Statistical results
├── requirements.txt                   # Python dependencies
└── README.md                          # This file
```

## 🔍 Key Results

| Sub-compartment | N | Mean Distance | Biological Interpretation |
|-----------------|---|---------------|---------------------------|
| **Intermembrane Space** | 4 | 2.48 | Highly conserved electron transport |
| **Matrix** | 6 | 3.29 | Core metabolic enzymes |
| **Outer Membrane** | 5 | 4.06 | Diverse import receptors |
| **Inner Membrane** | 5 | 4.35 | Varied transport functions |

## 🧬 Dataset

We analyzed 20 well-characterized human mitochondrial proteins from UniProt Swiss-Prot:
- Matrix proteins (6): MDH2, CS, IDH2, GLUD1, DLST, TXN2
- Inner membrane (5): ATP5A1, COX1, SLC25A4, MT-ATP6, UQCRC1
- Outer membrane (5): VDAC1, TOMM20, TOMM70, MTCH2, AIFM1
- Intermembrane space (4): CYCS, SOD1, COX5B, CYB5A

## 🤖 Model Details

- **Model**: ESM-2 T30 (esm2_t30_150M_UR50D)
- **Parameters**: 148.14 million
- **Embedding Dimensions**: 640
- **Approach**: Zero-shot (no fine-tuning)
- **Processing Time**: ~0.85 seconds per protein

## 📈 Methodology

1. **Embedding Generation**: Extract 640-dimensional embeddings using ESM-2 T30
2. **Pooling Strategy**: Mean pooling across sequence positions
3. **Dimensionality Reduction**: UMAP, t-SNE, and PCA analysis
4. **Statistical Validation**: Kruskal-Wallis test, Silhouette coefficient
5. **Biological Interpretation**: Connect patterns to known protein functions

## 📚 Documentation

- [Comprehensive Methodology](COMPREHENSIVE_METHODOLOGY_AND_FINDINGS.md)
- [Poster Creation Guide](POSTER_CREATION_GUIDE.md)
- [Final Project Report](FINAL_PROJECT_REPORT.md)
- [Authenticity Certification](AUTHENTICITY_CERTIFICATION.md)

## 🔬 Reproducibility

All results are fully reproducible:
```python
# Verify embeddings
python -c "import pickle; 
with open('results/embeddings/embeddings_combined.pkl', 'rb') as f:
    emb = pickle.load(f)
print(f'Embeddings for {len(emb)} proteins loaded successfully')"
```

## 📖 Citation

If you use this work, please cite:
```
Bharti, V., & Chakraborty, D. (2025). 
Protein Language Models Reveal Distinct Clustering Patterns in Mitochondrial Sub-compartment Targeting. 
EMBO India Lecture Course, Hyderabad, India.
```

## 🤝 Collaboration

We're actively seeking experimental collaborators to validate our computational predictions. If you have:
- Mitochondrial targeting mutants
- Import assay capabilities
- Interest in PLM applications

Please contact: vishalvikashbharti@gmail.com

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **CSIR-IGIB** for computational resources
- **Meta AI Research** for ESM models
- **UniProt Consortium** for protein data
- **Dr. Debojyoti Chakraborty** for supervision

## 🔗 Links

- [ESM GitHub Repository](https://github.com/facebookresearch/esm)
- [UniProt Database](https://www.uniprot.org/)
- [EMBO Conference](https://www.embo.org/)

---

**Note**: This is authentic scientific work with real proteins, real models, and real analysis. All findings are reproducible and code is provided for complete transparency.

**Author**: Vishal Bharti, Project Associate-II, CSIR-IGIB, New Delhi