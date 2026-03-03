import json
import glob
import os

def merge_json_files(directory_path, output_filepath):
    merged_data = []
    
    # Search for all json files in the directory
    json_files = glob.glob(os.path.join(directory_path, '*.json'))
    
    if not json_files:
        print(f"No JSON files found in {directory_path}")
        return
        
    for file_path in json_files:
        # Skip the output file if it's in the same directory
        if os.path.abspath(file_path) == os.path.abspath(output_filepath):
            continue
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    merged_data.extend(data)
                    print(f"Merged {len(data)} entries from {os.path.basename(file_path)}")
                else:
                    print(f"Skipped {os.path.basename(file_path)}: Not a JSON array")
        except Exception as e:
            print(f"Error reading {os.path.basename(file_path)}: {e}")
            
    # Write the merged data to the output file
    try:
        with open(output_filepath, 'w', encoding='utf-8') as f:
            json.dump(merged_data, f, indent=4)
        print(f"\nSuccessfully merged {len(merged_data)} entries into {output_filepath}")
    except Exception as e:
        print(f"Error writing to {output_filepath}: {e}")

if __name__ == "__main__":
    dataset_dir = "/Users/sankalp/Desktop/Switch Plan/Orchestration_Agent/dataset"
    output_file = "/Users/sankalp/Desktop/Switch Plan/Orchestration_Agent/dataset/dataset.json"
    
    merge_json_files(dataset_dir, output_file)
