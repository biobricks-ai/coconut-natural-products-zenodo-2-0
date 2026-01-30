import pandas as pd
import os
import zipfile
import glob

def build_brick():
    download_dir = "download"
    brick_dir = "brick"
    os.makedirs(brick_dir, exist_ok=True)
    
    # Check for zip files and extract
    zip_files = glob.glob(os.path.join(download_dir, "*.zip"))
    for zf in zip_files:
        print(f"Extracting {zf}...")
        with zipfile.ZipFile(zf, 'r') as zip_ref:
            zip_ref.extractall(download_dir)
            
    # Prefer CSV
    csv_files = glob.glob(os.path.join(download_dir, "*.csv"))
    
    df = None
    
    if csv_files:
        csv_file = max(csv_files, key=os.path.getsize)
        print(f"Processing CSV: {csv_file}")
        try:
            df = pd.read_csv(csv_file, low_memory=False)
        except:
            df = pd.read_csv(csv_file, sep=';', low_memory=False)
            
    if df is not None:
        # Standardize column names
        df.columns = [c.lower().replace(' ', '_').replace('-', '_') for c in df.columns]
        
        # Rename columns to standardized names
        if 'canonical_smiles' in df.columns:
            df = df.rename(columns={'canonical_smiles': 'smiles'})
        elif 'smi' in df.columns:
            df = df.rename(columns={'smi': 'smiles'})
            
        if 'identifier' in df.columns:
            df = df.rename(columns={'identifier': 'coconut_id'})
            
        # Save to parquet
        output_path = os.path.join(brick_dir, "data.parquet")
        df.to_parquet(output_path, index=False)
        print(f"Saved {len(df)} records to {output_path}")
    else:
        print("No suitable data file found.")
        exit(1)

if __name__ == "__main__":
    build_brick()
