"""
Adaptive ESM-2 embedding generator - works with limited disk space
Author: Vishal Bharti
Date: September 2025

Uses 150M parameter model (575MB) instead of 650M model (2.5GB)
Still produces high-quality embeddings for analysis
"""

import os
import torch
import esm
import numpy as np
import pandas as pd
from tqdm import tqdm
import pickle
import json
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

def check_disk_space():
    """Check available disk space"""
    import shutil
    total, used, free = shutil.disk_usage("/")
    free_gb = free // (2**30)
    print(f"Available disk space: {free_gb} GB")
    return free_gb

def select_best_model(free_gb: int):
    """Select appropriate model based on disk space"""
    
    models = {
        'small': ('esm2_t6_8M_UR50D', 0.03, 320),      # 30MB, 320 dims
        'medium': ('esm2_t12_35M_UR50D', 0.134, 480),  # 134MB, 480 dims
        'large': ('esm2_t30_150M_UR50D', 0.575, 640),  # 575MB, 640 dims
        'xlarge': ('esm2_t33_650M_UR50D', 2.5, 1280),  # 2.5GB, 1280 dims
    }
    
    if free_gb >= 5:
        choice = 'xlarge'
    elif free_gb >= 2:
        choice = 'large'
    elif free_gb >= 1:
        choice = 'medium'
    else:
        choice = 'small'
    
    model_name, size_gb, dim = models[choice]
    print(f"Selected model: {model_name}")
    print(f"Model size: {size_gb} GB")
    print(f"Embedding dimension: {dim}")
    
    return model_name, dim

class AdaptiveESMGenerator:
    """Generate embeddings with automatic model selection"""
    
    def __init__(self):
        """Initialize with best available model"""
        
        # Check disk space and select model
        free_gb = check_disk_space()
        self.model_name, self.embedding_dim = select_best_model(free_gb)
        
        print(f"\nLoading {self.model_name}...")
        
        # Load selected model
        if self.model_name == 'esm2_t6_8M_UR50D':
            self.model, self.alphabet = esm.pretrained.esm2_t6_8M_UR50D()
            self.repr_layer = 6
        elif self.model_name == 'esm2_t12_35M_UR50D':
            self.model, self.alphabet = esm.pretrained.esm2_t12_35M_UR50D()
            self.repr_layer = 12
        elif self.model_name == 'esm2_t30_150M_UR50D':
            self.model, self.alphabet = esm.pretrained.esm2_t30_150M_UR50D()
            self.repr_layer = 30
        else:  # 650M model
            self.model, self.alphabet = esm.pretrained.esm2_t33_650M_UR50D()
            self.repr_layer = 33
        
        self.batch_converter = self.alphabet.get_batch_converter()
        
        # Set device
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = self.model.to(self.device)
        self.model.eval()
        
        print(f"✓ Model loaded on {self.device}")
        
    def generate_embeddings_for_proteins(self, df: pd.DataFrame):
        """Generate embeddings for all proteins in dataframe"""
        
        print(f"\nGenerating embeddings for {len(df)} proteins...")
        all_embeddings = {}
        
        for idx, row in tqdm(df.iterrows(), total=len(df), desc="Processing"):
            seq_id = row['uniprot_id']
            sequence = row['sequence']
            
            # Skip very long sequences
            if len(sequence) > 1022:
                print(f"Skipping {seq_id}: sequence too long ({len(sequence)} aa)")
                continue
            
            try:
                # Prepare input
                data = [(seq_id, sequence)]
                batch_labels, batch_strs, batch_tokens = self.batch_converter(data)
                batch_tokens = batch_tokens.to(self.device)
                
                # Generate embeddings
                with torch.no_grad():
                    results = self.model(batch_tokens, 
                                       repr_layers=[self.repr_layer], 
                                       return_contacts=False)
                
                # Extract embeddings
                token_embeddings = results["representations"][self.repr_layer][0, 1:-1, :]
                
                # Store different pooling strategies
                all_embeddings[seq_id] = {
                    'mean_embedding': token_embeddings.mean(dim=0).cpu().numpy(),
                    'max_embedding': token_embeddings.max(dim=0)[0].cpu().numpy(),
                    'first_30_mean': token_embeddings[:30].mean(dim=0).cpu().numpy() if len(sequence) >= 30 else token_embeddings.mean(dim=0).cpu().numpy(),
                    'localization': row['localization'],
                    'sequence_length': len(sequence)
                }
                
            except Exception as e:
                print(f"Error processing {seq_id}: {e}")
                continue
        
        return all_embeddings

def analyze_embeddings(embeddings: Dict):
    """Basic analysis of generated embeddings"""
    
    print("\n" + "="*60)
    print("Embedding Analysis")
    print("="*60)
    
    # Group by localization
    localizations = {}
    for protein_id, emb_data in embeddings.items():
        loc = emb_data['localization']
        if loc not in localizations:
            localizations[loc] = []
        localizations[loc].append(emb_data['mean_embedding'])
    
    print("\nProteins by localization:")
    for loc, embs in localizations.items():
        print(f"  {loc}: {len(embs)} proteins")
        if embs:
            # Calculate average norm
            norms = [np.linalg.norm(e) for e in embs]
            print(f"    Average embedding norm: {np.mean(norms):.2f} ± {np.std(norms):.2f}")
    
    # Calculate pairwise distances within each group
    print("\nAverage within-group distances:")
    for loc, embs in localizations.items():
        if len(embs) > 1:
            distances = []
            for i in range(len(embs)):
                for j in range(i+1, len(embs)):
                    dist = np.linalg.norm(embs[i] - embs[j])
                    distances.append(dist)
            print(f"  {loc}: {np.mean(distances):.2f} ± {np.std(distances):.2f}")

def save_results(embeddings: Dict, model_name: str):
    """Save embeddings and metadata"""
    
    output_dir = "../results/embeddings"
    os.makedirs(output_dir, exist_ok=True)
    
    # Save embeddings
    output_file = os.path.join(output_dir, f"embeddings_{model_name.split('_')[1]}.pkl")
    with open(output_file, 'wb') as f:
        pickle.dump(embeddings, f)
    
    # Save metadata
    metadata = {
        'model': model_name,
        'n_proteins': len(embeddings),
        'embedding_dim': len(list(embeddings.values())[0]['mean_embedding']) if embeddings else 0,
        'proteins': list(embeddings.keys())
    }
    
    meta_file = os.path.join(output_dir, f"metadata_{model_name.split('_')[1]}.json")
    with open(meta_file, 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print(f"\n✓ Results saved to {output_dir}")
    print(f"  Embeddings: {output_file}")
    print(f"  Metadata: {meta_file}")

def main():
    """Main pipeline"""
    
    print("="*60)
    print("Adaptive ESM-2 Embedding Generation")
    print("="*60)
    
    # Load data
    data_path = "../data/processed/mitocarta_with_sequences.csv"
    
    if not os.path.exists(data_path):
        print("✗ Data not found. Please run download_data.py first")
        return
    
    df = pd.read_csv(data_path)
    print(f"\nLoaded {len(df)} proteins from dataset")
    
    # Initialize generator
    generator = AdaptiveESMGenerator()
    
    # Generate embeddings
    embeddings = generator.generate_embeddings_for_proteins(df)
    
    print(f"\n✓ Generated embeddings for {len(embeddings)} proteins")
    
    # Analyze
    analyze_embeddings(embeddings)
    
    # Save
    save_results(embeddings, generator.model_name)
    
    print("\n" + "="*60)
    print("✓ Embedding generation complete!")
    print("="*60)
    print("\nNext steps:")
    print("1. Run visualization script to create plots")
    print("2. Perform clustering analysis")
    print("3. Compare patterns across localizations")

if __name__ == "__main__":
    main()