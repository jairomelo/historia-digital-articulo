import re
from pathlib import Path
import argparse

def words_in_file(file, exclude_links) -> int:
    with open(file, "r") as f:
        txt = f.read()
        
        if exclude_links:
            txt = re.sub(r'https?://\S+|www\.\S+|\[.*?\]', '', txt)
            
        words = re.findall(r'\b\w+\b', txt)
        return len(words)
    
def words_in_directory(directory, files_ext='md', exclude_links=True) -> None:
    files = list(Path(directory).rglob(f"*.{files_ext}"))
    wc = [words_in_file(f, exclude_links) for f in files]
    print(sum(wc))

def main():
    parser = argparse.ArgumentParser(description="Count words in a directory")
    
    parser.add_argument("directory", help="Relative path of the directory")
    parser.add_argument("-e", "--file_extension", type=str, default="md", help="Extension of the files to be counted. Remove leading dot")
    
    args = parser.parse_args()
    
    words_in_directory(args.directory, args.file_extension)
    
if __name__ == "__main__":
    main()