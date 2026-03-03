import json
import glob
import os

def count_json_entries(directory_path):
    total_entries = 0
    unique_entries_set = set()
    
    # Search for all json files in the directory
    json_files = glob.glob(os.path.join(directory_path, '*.json'))
    
    if not json_files:
        print(f"No JSON files found in {directory_path}")
        return 0, 0, 0
        
    for file_path in json_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    count = len(data)
                    print(f"{os.path.basename(file_path)}: {count} entries")
                    total_entries += count
                    
                    # Track unique entries (using json string representation with sorted keys for consistency)
                    for item in data:
                        if isinstance(item, dict):
                            # Ensure we can hash it by converting to a consistent string
                            item_str = json.dumps(item, sort_keys=True)
                            unique_entries_set.add(item_str)
                else:
                    print(f"{os.path.basename(file_path)}: Not a JSON array")
        except Exception as e:
            print(f"Error reading {os.path.basename(file_path)}: {e}")
            
    unique_count = len(unique_entries_set)
    duplicate_count = total_entries - unique_count
    
    print(f"\nTotal entries: {total_entries}")
    print(f"Unique entries: {unique_count}")
    print(f"Duplicate entries: {duplicate_count}")
    
    return total_entries, unique_count, duplicate_count

if __name__ == "__main__":
    directory = "/Users/sankalp/Desktop/Switch Plan/Orchestration_Agent/dataset"
    count_json_entries(directory)
