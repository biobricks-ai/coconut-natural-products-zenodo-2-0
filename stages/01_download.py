import requests
import os
import sys

def download_data():
    record_id = "13692394"
    url = f"https://zenodo.org/api/records/{record_id}"
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Failed to fetch record metadata: {response.status_code}")
        sys.exit(1)
    
    data = response.json()
    files = data.get('files', [])
    
    download_dir = "download"
    os.makedirs(download_dir, exist_ok=True)
    
    # Prefer CSV
    target_files = [f for f in files if f['key'].endswith('.csv.zip')]
    if not target_files:
        target_files = [f for f in files if f['key'].endswith('.zip')]
    
    if target_files:
        file_info = target_files[0]
        filename = file_info['key']
        download_url = file_info['links']['self']
        
        print(f"Downloading {filename}...")
        file_path = os.path.join(download_dir, filename)
        
        # Check if file exists and has same size
        if os.path.exists(file_path):
             if os.path.getsize(file_path) == file_info['size']:
                 print(f"File {filename} already exists and matches size. Skipping.")
                 return

        with requests.get(download_url, stream=True) as r:
            r.raise_for_status()
            with open(file_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        print(f"Downloaded {filename}")
    else:
        print("No suitable file found.")

if __name__ == "__main__":
    download_data()
