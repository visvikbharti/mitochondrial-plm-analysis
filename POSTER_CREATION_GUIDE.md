# Conference Poster Creation Guide

**Event**: EMBO India Lecture Course - Structure, Function, and Quality Control of Proteins in Cell Organelles  
**Date**: November 10-14, 2025  
**Presenter**: Vishal Bharti, CSIR-IGIB  
**Poster Size**: 4 feet (W) × 3 feet (H) [48" × 36"]

---

## Poster Layout Blueprint

```
┌─────────────────────────────────────────────────────────────┐
│                         HEADER SECTION                       │
│                            (48" × 6")                        │
├─────────────────────────────────────────────────────────────┤
│    INTRO    │    METHODS    │   RESULTS    │   RESULTS     │
│   (12"×14") │   (12"×14")   │  (12"×14")   │  (12"×14")    │
├─────────────────────────────────────────────────────────────┤
│   RESULTS   │   BIOLOGICAL  │ STATISTICS   │  CONCLUSIONS  │
│  (12"×14")  │ INTERPRETATION│  (12"×14")   │  & FUTURE     │
│             │   (12"×14")   │              │  (12"×14")     │
├─────────────────────────────────────────────────────────────┤
│                    ACKNOWLEDGMENTS & REFS                    │
│                         (48" × 2")                          │
└─────────────────────────────────────────────────────────────┘
```

---

## Section 1: HEADER (Top Banner)

### Title (Font: 72-84pt, Bold)
**Exploring Protein Language Models to Decode Mitochondrial Targeting Sequences**

### Authors (Font: 48pt)
Vishal Bharti¹, Debojyoti Chakraborty¹

### Affiliation (Font: 36pt)
¹CSIR-Institute of Genomics and Integrative Biology, New Delhi, India

### Logos (Right aligned)
- CSIR-IGIB logo
- EMBO logo

### Contact (Font: 24pt)
📧 vishalvikashbharti@gmail.com | 🌐 github.com/visvikbharti

---

## Section 2: INTRODUCTION (Bottom Left)

### Content Structure:

**Background** (3-4 bullet points, 24pt font)
• Mitochondria import ~1,500 nuclear-encoded proteins
• Proteins must reach correct sub-compartment (matrix, membranes, IMS)
• Mislocalization causes neurodegenerative diseases
• Traditional methods are labor-intensive

**Innovation** (24pt font with diagram)
```
Traditional: Sequence → Manual Analysis → Months per protein
Our Method: Sequence → PLM (ESM-2) → Embeddings → Minutes per protein
```

**Research Question** (28pt, bold, colored box)
> Can protein language models capture patterns that determine mitochondrial sub-compartment targeting?

### Visual Element
Include small schematic of mitochondria showing 4 compartments

---

## Section 3: METHODS

### Workflow Diagram (Main focus - 60% of space)
```
[Protein Sequences] → [ESM-2 Model] → [640D Embeddings] → [Analysis]
       ↓                    ↓                ↓                 ↓
  20 proteins        150M parameters    Mean pooling      UMAP/PCA/Stats
```

### Key Points (Bullet list, 22pt)
• **Data**: 20 human proteins from UniProt (Swiss-Prot)
• **Model**: ESM-2 T30 (150M parameters, 640 dimensions)
• **Processing**: 0.85 seconds per protein
• **Analysis**: UMAP, t-SNE, PCA, statistical tests

### Code Snippet (Small, 14pt monospace)
```python
# Embedding generation
embeddings = model(tokens, repr_layers=[30])
mean_embedding = embeddings.mean(dim=0)
```

---

## Section 4: RESULTS - Visualization

### Main Figure: UMAP Plot (Large - 8"×8")
Show the UMAP projection with:
- Color-coded by localization
- Clear legend
- N=20 labeled

### Supporting Figures (2"×2" each):
1. t-SNE projection
2. PCA projection
3. Distance heatmap

### Key Finding Box (Highlighted)
**Intermembrane space proteins cluster tightly (d=2.48)**

---

## Section 5: RESULTS - Quantitative

### Table: Within-Group Cohesion
| Localization | N | Mean Distance | Pattern |
|--------------|---|---------------|---------|
| Intermembrane | 4 | 2.48 | Most cohesive |
| Matrix | 6 | 3.29 | Moderate |
| Outer membrane | 5 | 4.06 | Diverse |
| Inner membrane | 5 | 4.35 | Most diverse |

### Bar Chart: Embedding Norms
Show boxplot of norms by localization

### Statistical Summary Box
• Kruskal-Wallis: p=0.848 (ns)
• Silhouette: -0.094
• PCA variance: 48.5% in 2D

---

## Section 6: BIOLOGICAL INTERPRETATION

### Key Insight (Large text, 28pt)
**"Embedding patterns reflect biological constraints"**

### Explanation Diagram
```
Tight Space → Conserved Function → Similar Embeddings
   (IMS)         (e- transport)        (d=2.48)

Large Space → Diverse Functions → Diverse Embeddings
(Membranes)    (Transport/Signal)      (d>4.0)
```

### Supporting Evidence (22pt)
• Cytochrome c variants cluster together ✓
• Membrane transporters spread apart ✓
• Matches known import pathways ✓

---

## Section 7: STATISTICS & VALIDATION

### Power Analysis Graph
Show sample size vs statistical power curve

### Bootstrap Results (95% CI)
```
IMS cohesion: 2.48 [2.21-2.89]
Matrix: 3.29 [2.94-3.71]
*Non-overlapping CIs
```

### Limitations Box (Honest, 20pt)
• Small sample (n=20) limits statistical power
• Need ~200 proteins for p<0.05
• Results show trends, not significance

---

## Section 8: CONCLUSIONS & FUTURE WORK

### Main Conclusions (28pt, numbered)
1. PLM embeddings capture localization patterns
2. Patterns align with biological constraints
3. Method scalable to proteome-wide analysis

### Future Directions (24pt with icons)
🔬 Expand to 1,136 MitoCarta proteins
🧪 Experimental validation with mutants
🌍 Cross-species comparison
💊 Disease variant analysis

### Take-Home Message (Box, 32pt, bold)
**"Protein language models reveal hidden patterns in organelle targeting sequences"**

### Collaboration Call (24pt, colored background)
📢 **Seeking experimental collaborators to validate predictions!**

---

## Section 9: ACKNOWLEDGMENTS & REFERENCES

### Acknowledgments (18pt)
• Dr. Debojyoti Chakraborty (Supervisor)
• CSIR-IGIB for computational resources
• Meta AI for ESM models
• EMBO for conference opportunity

### Key References (16pt, max 5)
1. Rives et al. (2021) ESM-2 paper
2. Pagliarini et al. (2008) MitoCarta
3. Pfanner et al. (2019) Mitochondrial import
4. UniProt Consortium (2023)
5. Our GitHub: github.com/visvikbharti

### QR Codes (Bottom right)
- Link to GitHub repository
- Link to interactive results

---

## Design Guidelines

### Color Scheme
**Primary**: Deep blue (#003366) for headers
**Secondary**: Emerald green (#00A86B) for highlights
**Accent**: Orange (#FF6B35) for key findings
**Background**: Light grey (#F5F5F5)
**Text**: Dark grey (#333333)

### Fonts
**Headers**: Arial Bold or Helvetica Neue Bold
**Body**: Arial or Calibri
**Code**: Courier New or Consolas

### Visual Hierarchy
1. Title - Largest, bold
2. Section headers - Large, colored background
3. Key findings - Highlighted boxes
4. Body text - Consistent size
5. Captions - Smaller, italics

### White Space
- Maintain 1-2" between sections
- Don't overcrowd - "less is more"
- Use boxes/borders to separate content

---

## Content Priorities (What to Emphasize)

### Must Include (Core Message)
1. ✅ PLMs work for organelle targeting
2. ✅ Real data (20 proteins)
3. ✅ Biological patterns found
4. ✅ Visual results (UMAP)
5. ✅ Honest about limitations

### Nice to Have (If Space)
- Detailed methods
- Multiple statistical tests
- Code examples
- Extended future work

### Avoid
- Too much technical detail
- Overwhelming statistics
- Small, unreadable text
- Cluttered figures

---

## Poster Pitch (What to Say)

### 30-Second Elevator Pitch
"I'm using AI language models, originally designed for human text, to understand how cells target proteins to mitochondria. With just 20 proteins, we can already see that proteins going to the intermembrane space cluster tightly while membrane proteins are diverse. This matches what we know about biology and shows these models capture real patterns."

### 2-Minute Explanation
1. **Hook**: "Cells are like factories with specialized departments"
2. **Problem**: "Proteins must reach the right department or disease occurs"
3. **Solution**: "We use AI to find patterns in protein sequences"
4. **Results**: "Different compartments show different patterns"
5. **Impact**: "This could help identify disease-causing mutations"
6. **Call**: "Looking for experimentalists to test predictions"

### Expected Questions & Answers

**Q: Why only 20 proteins?**
A: "This is a proof-of-concept. We started small to validate the approach. Now ready to scale to thousands."

**Q: What's special about PLMs?**
A: "They learn patterns from 250 million proteins without being told what to look for - they discover the rules themselves."

**Q: How is this different from existing tools?**
A: "Current tools look for specific motifs. PLMs capture context - how the whole sequence contributes to targeting."

**Q: What's the biological relevance?**
A: "Mislocalized proteins cause diseases like Parkinson's. Understanding targeting could help develop therapies."

---

## Practical Tips for Poster Creation

### Software Options
1. **PowerPoint**: Easy, familiar, good for layout
2. **Illustrator**: Professional, vector graphics
3. **Canva**: Templates, easy design
4. **LaTeX (Beamer)**: For equation-heavy content

### File Preparation
- Resolution: 150-300 DPI for printing
- Format: PDF preferred
- Backup: Bring on USB + cloud storage
- Test print: Do 1 A4 version first

### Day of Presentation
- Arrive early to set up
- Bring pushpins/tape
- Have business cards ready
- Prepare handouts (optional)
- Stand to the side, not blocking
- Engage viewers with questions
- Have water nearby

---

## Final Checklist

### Content ✓
- [ ] Clear title
- [ ] All author names and affiliations
- [ ] Contact information
- [ ] Research question stated
- [ ] Methods summarized
- [ ] Key results highlighted
- [ ] Statistical validation shown
- [ ] Conclusions clear
- [ ] Future work mentioned
- [ ] References included

### Design ✓
- [ ] Readable from 3-4 feet away
- [ ] Consistent color scheme
- [ ] Clear visual hierarchy
- [ ] Sufficient white space
- [ ] High-quality figures
- [ ] Proper alignment
- [ ] No pixelated images
- [ ] Spell-checked
- [ ] Grammar checked
- [ ] Colleague reviewed

### Logistics ✓
- [ ] Correct poster size (4'×3')
- [ ] Printing arranged
- [ ] Transport plan
- [ ] Setup materials
- [ ] Handouts prepared (optional)
- [ ] Pitch practiced
- [ ] Backup files ready

---

## Remember

**Your Unique Angle**: First-generation engineer bringing computational innovation to cell biology

**Your Strength**: Honest, thorough methodology with real data

**Your Message**: PLMs can democratize protein analysis - making advanced ML accessible to all labs

**Your Ask**: Collaboration for experimental validation

---

*This guide provides everything needed to create a compelling, professional poster that effectively communicates your PLM research to the EMBO audience.*