import spacy
from pathlib import Path
import sys

class Anonymizer:
    def __init__(self, model_path=None):
        if model_path is None:
            model_path = Path(__file__).parent / "model"
            
        if not model_path.exists():
            print(f"Model not found at {model_path}")
            print("Please ensure you have trained the model and placed it in the pii_anonymizer/model/ directory.")
            sys.exit(1)

        print(f"Loading model from {model_path}...")
        try:
            self.nlp = spacy.load(model_path)
            print("Model loaded successfully.")
        except Exception as e:
            print(f"Failed to load model: {e}")
            sys.exit(1)

    def anonymize_text(self, text):
        doc = self.nlp(text)
        text_chars = list(text)
        
        for ent in sorted(doc.ents, key=lambda e: e.start_char, reverse=True):
            start = ent.start_char
            end = ent.end_char
            label = ent.label_
            token = f"{{{label}}}" 
            text_chars[start:end] = list(token)
            
        return "".join(text_chars)

    def process_file(self, input_path, output_path):
        input_path = Path(input_path)
        output_path = Path(output_path)
        
        if not input_path.exists():
            print(f"File {input_path} not found.")
            return

        print(f"Processing {input_path.name}...")
        
        try:
            with open(input_path, "r", encoding="utf-8") as f_in, \
                 open(output_path, "w", encoding="utf-8") as f_out:
                
                for line in f_in:
                    if line.strip():
                        anonymized_line = self.anonymize_text(line)
                        f_out.write(anonymized_line)
                    else:
                        f_out.write(line)
                
            print(f"Saved anonymized file to: {output_path}")
            
        except Exception as e:
            print(f"Error processing file: {e}")