# GitHub Repository Setup Instructions

## Step 1: Create Repository on GitHub

1. Go to https://github.com/visvikbharti
2. Click the green "New" button or go to https://github.com/new
3. Repository settings:
   - **Repository name**: `mitochondrial-plm-analysis`
   - **Description**: "Analyzing mitochondrial protein targeting using ESM-2 protein language models - EMBO 2025"
   - **Public/Private**: Public (for scientific transparency)
   - **Initialize**: DO NOT add README, .gitignore, or license (we have them)
4. Click "Create repository"

## Step 2: Prepare Local Repository

First, let's replace the current README with our GitHub version:

```bash
cd /Users/vishalbharti/Downloads/EMBO_Conference_CCMB/PLM_Organelle_Targeting

# Backup current README
mv README.md README_LOCAL.md

# Use GitHub README
mv README_GITHUB.md README.md
```

## Step 3: Initialize Git and Push

```bash
# Initialize git repository
git init

# Add all files (respecting .gitignore)
git add .

# Create initial commit
git commit -m "Initial commit: PLM analysis for mitochondrial protein targeting

- Complete analysis pipeline for 20 mitochondrial proteins
- ESM-2 embeddings and clustering analysis
- Key finding: IMS proteins cluster tightly (d=2.48)
- For EMBO India Lecture Course 2025

Co-authored-by: Vishal Bharti <vishalvikashbharti@gmail.com>"

# Add remote origin (replace USERNAME with your GitHub username)
git remote add origin https://github.com/visvikbharti/mitochondrial-plm-analysis.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 4: Verify Upload

1. Go to https://github.com/visvikbharti/mitochondrial-plm-analysis
2. Verify all files are uploaded
3. Check that README displays correctly
4. Ensure .gitignore is working (plm_env/ should not be uploaded)

## Step 5: Add Repository Topics

On the repository page, click the gear icon next to "About" and add topics:
- `protein-language-models`
- `esm-2`
- `mitochondria`
- `computational-biology`
- `bioinformatics`
- `deep-learning`
- `protein-targeting`
- `subcellular-localization`

## Step 6: Update Abstract Reference

Since we mentioned GitHub in the abstract, ensure the link works:
- Repository URL: https://github.com/visvikbharti/mitochondrial-plm-analysis

## Important Notes

### What Will Be Uploaded:
✅ Source code (src/*.py)
✅ Data (combined_proteins.csv)
✅ Results (embeddings, figures)
✅ Documentation (all .md files)
✅ Requirements.txt
✅ LICENSE

### What Will NOT Be Uploaded:
❌ Virtual environment (plm_env/) - Too large, users will recreate
❌ __pycache__ directories
❌ .DS_Store files
❌ Any .pyc files

### File Size Considerations

GitHub has file size limits:
- Warning for files > 50MB
- Hard limit at 100MB

Our largest file:
- `embeddings_combined.pkl` (~84KB) ✅ Safe

## Alternative: Quick Command

If you're comfortable with git, here's the one-liner after creating the repo on GitHub:

```bash
cd /Users/vishalbharti/Downloads/EMBO_Conference_CCMB/PLM_Organelle_Targeting && \
mv README.md README_LOCAL.md && mv README_GITHUB.md README.md && \
git init && git add . && \
git commit -m "Initial commit: PLM analysis for mitochondrial targeting - EMBO 2025" && \
git remote add origin https://github.com/visvikbharti/mitochondrial-plm-analysis.git && \
git branch -M main && git push -u origin main
```

## Troubleshooting

### If you get authentication errors:
1. You may need to use a Personal Access Token instead of password
2. Go to GitHub Settings > Developer settings > Personal access tokens
3. Generate a new token with 'repo' permissions
4. Use the token as your password when pushing

### If files are too large:
```bash
# Check file sizes
find . -size +50M -type f

# If needed, use Git LFS for large files
git lfs track "*.pkl"
git add .gitattributes
```

## Post-Upload Tasks

1. **Add a Release**:
   - Go to Releases > Create a new release
   - Tag: `v1.0.0`
   - Title: "EMBO 2025 Conference Version"
   - Description: Include key findings

2. **Enable GitHub Pages** (optional):
   - Settings > Pages
   - Source: Deploy from a branch
   - Branch: main, folder: / (root)

3. **Add Citation File**:
   Create `CITATION.cff` for automatic citations

---

## Summary

After following these steps, your repository will be:
- ✅ Publicly accessible
- ✅ Properly documented
- ✅ Reproducible
- ✅ Citable
- ✅ Ready for conference presentation

**Repository URL for Abstract**: https://github.com/visvikbharti/mitochondrial-plm-analysis

---

*Remember: This makes your work open science - be proud of your contribution!*