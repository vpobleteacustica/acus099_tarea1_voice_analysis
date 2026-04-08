import os
import unicodedata

DATA_PATH = "data/vowels"

def normalize(text):
    # quitar tildes
    text = unicodedata.normalize('NFKD', text).encode('ASCII', 'ignore').decode()
    # pasar a minúsculas
    return text.lower()

for filename in os.listdir(DATA_PATH):
    if filename.endswith(".wav"):
        new_name = normalize(filename)
        
        old_path = os.path.join(DATA_PATH, filename)
        new_path = os.path.join(DATA_PATH, new_name)
        
        os.rename(old_path, new_path)
        print(f"{filename} -> {new_name}")