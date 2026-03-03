import json
import glob
import os
from collections import defaultdict

def count_labels(directory_path):
    label_counts = defaultdict(int)
    
    # Search for all json files in the directory
    json_files = glob.glob(os.path.join(directory_path, '*.json'))
    
    if not json_files:
        print(f"No JSON files found in {directory_path}")
        return
        
    for file_path in json_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict) and 'label' in item:
                            label_counts[item['label']] += 1
        except Exception as e:
            print(f"Error reading {os.path.basename(file_path)}: {e}")
            
    # Print the results formatted
    for label, count in sorted(label_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"{label:<15} ~{count}")

if __name__ == "__main__":
    # Get the parent directory of 'lib' to find the 'dataset' directory
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    dataset_dir = os.path.join(base_dir, "dataset")
    
    # Fallback to the absolute path if dataset isn't found using relative path
    if not os.path.exists(dataset_dir) or not os.path.isdir(dataset_dir):
         dataset_dir = "/Users/sankalp/Desktop/Switch Plan/Orchestration_Agent/dataset"
         
    count_labels(dataset_dir)
