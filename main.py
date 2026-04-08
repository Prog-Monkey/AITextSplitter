from pathlib import Path

# ====== CONFIG ======
INPUT_FILE = "input.txt"      # your original document
OUTPUT_DIR = "chunks"         # folder for split files
CHUNK_SIZE = 25000            # characters per chunk (safe limit)
# ====================

# Read original text
input_path = Path(INPUT_FILE)
text = input_path.read_text(encoding="utf-8")

# Create output directory (does not affect original file)
output_path = Path(OUTPUT_DIR)
output_path.mkdir(exist_ok=True)

# Split and write chunks
for i in range(0, len(text), CHUNK_SIZE):
    chunk = text[i:i + CHUNK_SIZE]
    chunk_number = i // CHUNK_SIZE + 1
    chunk_file = output_path / f"{input_path.stem}_part{chunk_number}.txt"
    chunk_file.write_text(chunk, encoding="utf-8")

print(f"Done! Split into {chunk_number} chunks.")
print(f"Original file preserved: {INPUT_FILE}")
