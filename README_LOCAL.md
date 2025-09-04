# Protein Language Models for Mitochondrial Targeting Sequence Analysis

## Project Overview
This project explores how protein language models (PLMs), specifically ESM-2, can identify and characterize mitochondrial targeting sequences. We aim to understand whether PLM embeddings capture biologically meaningful patterns that distinguish proteins targeted to different sub-mitochondrial compartments.

## Author
Vishal Bharti  
IGIB CSIR, New Delhi  
For EMBO India Lecture Course 2025

## Timeline (Sep 4 - Nov 10, 2025)

### Week 1-2 (Sep 4-17): Foundation & Setup
- [x] Project structure setup
- [ ] ESM-2 installation and testing
- [ ] MitoCarta3.0 data download and processing
- [ ] Basic embedding generation pipeline

### Week 3-4 (Sep 18-Oct 1): Data Processing
- [ ] Generate embeddings for all mitochondrial proteins
- [ ] Generate embeddings for control proteins
- [ ] Quality control and data validation
- [ ] Initial statistical analysis

### Week 5-6 (Oct 2-15): Analysis
- [ ] Clustering analysis (UMAP/t-SNE)
- [ ] Sub-compartment pattern identification
- [ ] Statistical significance testing
- [ ] Interesting case identification

### Week 7-8 (Oct 16-29): Interpretation & Visualization
- [ ] Attention pattern analysis
- [ ] Sequence motif extraction
- [ ] Figure generation for presentation
- [ ] Documentation completion

### Week 9-10 (Oct 30-Nov 10): Conference Preparation
- [ ] Poster/presentation design
- [ ] Practice presentation
- [ ] Final code cleanup
- [ ] Repository finalization

## Project Structure
```
PLM_Organelle_Targeting/
├── data/
│   ├── raw/              # Original datasets
│   └── processed/         # Processed data files
├── src/
│   ├── models/           # PLM implementations
│   ├── analysis/         # Analysis scripts
│   └── visualization/    # Plotting functions
├── notebooks/            # Jupyter notebooks for exploration
├── results/
│   ├── figures/          # Generated plots
│   └── embeddings/       # Saved embeddings
└── docs/                 # Documentation
```

## Key Research Questions
1. Do PLM embeddings naturally cluster proteins by sub-mitochondrial localization?
2. Can we identify specific embedding patterns that correlate with targeting efficiency?
3. What sequence features do PLMs consider important for organelle targeting?

## Methods
- **Model**: ESM-2 (650M parameter version for computational efficiency)
- **Dataset**: MitoCarta3.0 (validated mitochondrial proteins)
- **Analysis**: UMAP clustering, statistical testing, attention analysis
- **Validation**: Comparison with known targeting motifs

## Dependencies
- Python 3.8+
- PyTorch
- Fair-esm (Meta's ESM implementation)
- Scikit-learn
- UMAP-learn
- Pandas, NumPy, Matplotlib, Seaborn

## Current Status
**Project Start Date**: September 4, 2025  
**Status**: Environment setup phase  
**Next Steps**: Install dependencies and test ESM-2

## Notes
This is an ongoing research project. Results and methods may evolve as we discover new patterns and insights. All code and analysis will be kept transparent and reproducible.

## Contact
For collaboration or questions: vishalvikashbharti@gmail.com