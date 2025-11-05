import sys
import json
import hashlib

def load_dict_from_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            dictionary = json.load(file)
        return dictionary
    except FileNotFoundError:
        print(f"Error: File {file_path} not found")
        return None
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in {file_path}")
        return None
    except Exception as e:
        print("Error loading file: {e}")
        return None
    
def find_hash_in_dict(dictionary, target_hash):
    for key, value in dictionary.items():
        if value == target_hash:
            return key, value
    return None

def save_dict_to_txt(dictionary, file_path):
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(dictionary, file, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Error saving dictionary: {e}")

def compute_sha256(text):
    text_bytes = text.encode('utf-8')

    hash_object = hashlib.sha256()

    hash_object.update(text_bytes)

    hex_digest = hash_object.hexdigest()

    return hex_digest

def read_simple_file(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            content = file.readlines()
        return content
    except FileNotFoundError:
        print(f"Error: The file {path} don't exist")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None
    
content = read_simple_file("./passwords.txt")
data_base = {}
for i, line in enumerate(content, 1):
    sha256_value = compute_sha256(line.strip())
    data_base[line.strip()] = sha256_value

save_dict_to_txt(data_base, "./solution.txt")

if len(sys.argv) != 2:
    sys.exit(1)

target_hash = sys.argv[1]

file_path = "./solution.txt"
dictionary = load_dict_from_file(file_path)

result = find_hash_in_dict(dictionary, target_hash)

if result:
    key, value = result
    print(f"✓ Hash found!")
    print(f"  Key: {key}")
    print(f"  Hash: {value}")
else:
    print(f"✖ Hash not found in dictionary")