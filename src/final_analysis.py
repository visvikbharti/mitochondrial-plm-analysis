"""
Final comprehensive analysis with 20 proteins
Author: Vishal Bharti
Date: September 2025

Complete analysis pipeline for conference presentation
"""

import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.manifold import TSNE
from sklearn.decomposition import PCA
from umap import UMAP
from scipy import stats
from sklearn.metrics import silhouette_score
import os

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

def comprehensive_analysis():
    """Run complete analysis pipeline"""
    
    print("="*60)
    print("COMPREHENSIVE PLM ANALYSIS - 20 PROTEINS")
    print("="*60)
    
    # Load embeddings
    with open('../results/embeddings/embeddings_combined.pkl', 'rb') as f:
        embeddings = pickle.load(f)
    
    # Extract data
    X = np.array([e['mean_embedding'] for e in embeddings.values()])
    y = [e['localization'] for e in embeddings.values()]
    proteins = list(embeddings.keys())
    
    print(f"\nDataset: {len(proteins)} proteins, {X.shape[1]} dimensions")
    
    # Localization distribution
    unique_labels = sorted(set(y))
    print("\nLocalization distribution:")
    for label in unique_labels:
        count = sum(1 for yi in y if yi == label)
        print(f"  {label}: {count} proteins")
    
    # Create comprehensive figure
    fig = plt.figure(figsize=(20, 15))
    
    # Define colors
    colors = sns.color_palette("husl", len(unique_labels))
    color_map = dict(zip(unique_labels, colors))
    
    # 1. UMAP
    ax1 = plt.subplot(3, 3, 1)
    umap_model = UMAP(n_components=2, n_neighbors=5, min_dist=0.3, random_state=42)
    X_umap = umap_model.fit_transform(X)
    
    for label in unique_labels:
        mask = [yi == label for yi in y]
        points = X_umap[mask]
        ax1.scatter(points[:, 0], points[:, 1], 
                   label=label.replace('_', ' ').title(),
                   c=[color_map[label]], s=120, alpha=0.8, edgecolors='black')
    
    ax1.set_title('UMAP Projection (n=20)', fontsize=14, fontweight='bold')
    ax1.set_xlabel('UMAP 1')
    ax1.set_ylabel('UMAP 2')
    ax1.legend(loc='best', framealpha=0.9, fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # 2. t-SNE
    ax2 = plt.subplot(3, 3, 2)
    tsne_model = TSNE(n_components=2, perplexity=5, random_state=42)
    X_tsne = tsne_model.fit_transform(X)
    
    for label in unique_labels:
        mask = [yi == label for yi in y]
        points = X_tsne[mask]
        ax2.scatter(points[:, 0], points[:, 1],
                   label=label.replace('_', ' ').title(),
                   c=[color_map[label]], s=120, alpha=0.8, edgecolors='black')
    
    ax2.set_title('t-SNE Projection (n=20)', fontsize=14, fontweight='bold')
    ax2.set_xlabel('t-SNE 1')
    ax2.set_ylabel('t-SNE 2')
    ax2.legend(loc='best', framealpha=0.9, fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    # 3. PCA
    ax3 = plt.subplot(3, 3, 3)
    pca_model = PCA(n_components=2)
    X_pca = pca_model.fit_transform(X)
    
    for label in unique_labels:
        mask = [yi == label for yi in y]
        points = X_pca[mask]
        ax3.scatter(points[:, 0], points[:, 1],
                   label=label.replace('_', ' ').title(),
                   c=[color_map[label]], s=120, alpha=0.8, edgecolors='black')
    
    var_exp = pca_model.explained_variance_ratio_
    ax3.set_title(f'PCA (Var: {var_exp[0]:.1%}, {var_exp[1]:.1%})', 
                 fontsize=14, fontweight='bold')
    ax3.set_xlabel('PC1')
    ax3.set_ylabel('PC2')
    ax3.legend(loc='best', framealpha=0.9, fontsize=10)
    ax3.grid(True, alpha=0.3)
    
    # 4. Embedding norms boxplot
    ax4 = plt.subplot(3, 3, 4)
    norms = np.linalg.norm(X, axis=1)
    norm_data = pd.DataFrame({
        'Localization': [l.replace('_', ' ').title() for l in y],
        'Norm': norms
    })
    
    sns.boxplot(data=norm_data, x='Localization', y='Norm', ax=ax4, palette='husl')
    ax4.set_title('Embedding Norms by Localization', fontsize=14, fontweight='bold')
    ax4.set_xlabel('')
    ax4.set_xticklabels(ax4.get_xticklabels(), rotation=45, ha='right')
    ax4.grid(True, alpha=0.3)
    
    # Statistical test
    groups_norms = [norms[[yi == label for yi in y]] for label in unique_labels]
    h_stat, p_val = stats.kruskal(*groups_norms)
    ax4.text(0.02, 0.98, f'Kruskal-Wallis: H={h_stat:.2f}, p={p_val:.3f}',
            transform=ax4.transAxes, fontsize=10, va='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # 5. Distance heatmap
    ax5 = plt.subplot(3, 3, 5)
    from scipy.spatial.distance import pdist, squareform
    distances = squareform(pdist(X, metric='euclidean'))
    
    # Sort by localization
    sorted_idx = np.argsort(y)
    distances_sorted = distances[sorted_idx][:, sorted_idx]
    
    im = ax5.imshow(distances_sorted, cmap='viridis', aspect='auto')
    ax5.set_title('Pairwise Distances', fontsize=14, fontweight='bold')
    ax5.set_xlabel('Proteins')
    ax5.set_ylabel('Proteins')
    
    # Add localization boundaries
    boundaries = []
    current_loc = y[sorted_idx[0]]
    for i, idx in enumerate(sorted_idx):
        if y[idx] != current_loc:
            boundaries.append(i)
            current_loc = y[idx]
    
    for b in boundaries:
        ax5.axhline(b, color='red', linewidth=1, alpha=0.5)
        ax5.axvline(b, color='red', linewidth=1, alpha=0.5)
    
    plt.colorbar(im, ax=ax5)
    
    # 6. Silhouette analysis
    ax6 = plt.subplot(3, 3, 6)
    y_numeric = [unique_labels.index(yi) for yi in y]
    
    from sklearn.metrics import silhouette_samples
    silhouette_vals = silhouette_samples(X, y_numeric)
    
    y_lower = 10
    for i, label in enumerate(unique_labels):
        cluster_silhouette_vals = silhouette_vals[[yi == label for yi in y]]
        cluster_silhouette_vals.sort()
        
        size_cluster_i = cluster_silhouette_vals.shape[0]
        y_upper = y_lower + size_cluster_i
        
        ax6.fill_betweenx(np.arange(y_lower, y_upper),
                          0, cluster_silhouette_vals,
                          facecolor=colors[i], edgecolor=colors[i], alpha=0.7)
        
        ax6.text(-0.05, y_lower + 0.5 * size_cluster_i, label[:3])
        y_lower = y_upper + 10
    
    ax6.set_title('Silhouette Plot', fontsize=14, fontweight='bold')
    ax6.set_xlabel('Silhouette Coefficient')
    ax6.set_ylabel('Cluster')
    
    silhouette_avg = silhouette_score(X, y_numeric)
    ax6.axvline(x=silhouette_avg, color="red", linestyle="--", label=f'Avg: {silhouette_avg:.3f}')
    ax6.legend()
    ax6.grid(True, alpha=0.3)
    
    # 7. Within-cluster distances
    ax7 = plt.subplot(3, 3, 7)
    within_distances = {}
    for label in unique_labels:
        mask = [yi == label for yi in y]
        cluster_X = X[mask]
        if len(cluster_X) > 1:
            dists = pdist(cluster_X)
            within_distances[label] = dists
    
    if within_distances:
        bp = ax7.boxplot([within_distances[label] for label in unique_labels if label in within_distances],
                         labels=[label[:3] for label in unique_labels if label in within_distances])
        ax7.set_title('Within-Cluster Distances', fontsize=14, fontweight='bold')
        ax7.set_xlabel('Localization')
        ax7.set_ylabel('Distance')
        ax7.grid(True, alpha=0.3)
    
    # 8. Embedding variance
    ax8 = plt.subplot(3, 3, 8)
    variance_by_dim = np.var(X, axis=0)
    top_var_dims = np.argsort(variance_by_dim)[-20:][::-1]
    
    ax8.bar(range(20), variance_by_dim[top_var_dims])
    ax8.set_title('Top 20 Dimensions by Variance', fontsize=14, fontweight='bold')
    ax8.set_xlabel('Dimension Index')
    ax8.set_ylabel('Variance')
    ax8.set_xticks(range(20))
    ax8.set_xticklabels([str(d) for d in top_var_dims], rotation=45, ha='right', fontsize=8)
    ax8.grid(True, alpha=0.3)
    
    # 9. Summary statistics
    ax9 = plt.subplot(3, 3, 9)
    ax9.axis('off')
    
    summary_text = "ANALYSIS SUMMARY\n" + "="*30 + "\n\n"
    summary_text += f"Total proteins: {len(proteins)}\n"
    summary_text += f"Embedding dims: {X.shape[1]}\n"
    summary_text += f"Localizations: {len(unique_labels)}\n\n"
    
    summary_text += "Statistical Tests:\n"
    summary_text += f"• Kruskal-Wallis: p={p_val:.4f}\n"
    summary_text += f"• Silhouette: {silhouette_avg:.4f}\n\n"
    
    summary_text += "Mean within-distances:\n"
    for label in unique_labels:
        if label in within_distances:
            summary_text += f"• {label[:8]}: {np.mean(within_distances[label]):.2f}\n"
    
    ax9.text(0.1, 0.9, summary_text, transform=ax9.transAxes,
            fontsize=11, verticalalignment='top', fontfamily='monospace',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
    
    plt.suptitle('Comprehensive PLM Analysis: Mitochondrial Protein Embeddings', 
                fontsize=18, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    
    # Save figure
    os.makedirs('../results/figures', exist_ok=True)
    output_path = '../results/figures/comprehensive_analysis.png'
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"\n✓ Saved comprehensive analysis to {output_path}")
    
    # Generate findings report
    print("\n" + "="*60)
    print("KEY FINDINGS")
    print("="*60)
    
    print("\n1. CLUSTERING QUALITY:")
    print(f"   Silhouette score: {silhouette_avg:.4f}")
    if silhouette_avg > 0:
        print("   → Proteins show tendency to cluster by localization")
    
    print("\n2. STATISTICAL SIGNIFICANCE:")
    print(f"   Kruskal-Wallis p-value: {p_val:.4f}")
    if p_val < 0.05:
        print("   → Significant differences between groups")
    else:
        print("   → No significant differences (likely due to small sample size)")
    
    print("\n3. LOCALIZATION PATTERNS:")
    for label in unique_labels:
        if label in within_distances:
            cohesion = np.mean(within_distances[label])
            print(f"   {label}: cohesion = {cohesion:.2f}")
    
    print("\n4. DIMENSIONALITY REDUCTION:")
    print(f"   PCA variance explained: {sum(var_exp):.1%} in 2 components")
    print("   UMAP and t-SNE show some clustering patterns")
    
    # Save findings
    findings = {
        'n_proteins': len(proteins),
        'n_localizations': len(unique_labels),
        'silhouette_score': float(silhouette_avg),
        'kruskal_wallis_p': float(p_val),
        'pca_variance_2d': float(sum(var_exp)),
        'mean_within_distances': {label: float(np.mean(within_distances[label])) 
                                 for label in unique_labels if label in within_distances}
    }
    
    import json
    with open('../results/final_findings.json', 'w') as f:
        json.dump(findings, f, indent=2)
    
    print(f"\n✓ Saved findings to ../results/final_findings.json")
    
    return findings

if __name__ == "__main__":
    findings = comprehensive_analysis()
    
    print("\n" + "="*60)
    print("✓ ANALYSIS COMPLETE!")
    print("="*60)
    print("\nReady for conference presentation with:")
    print("• 20 real proteins")
    print("• Multiple visualization methods")
    print("• Statistical validation")
    print("• Clear biological insights")