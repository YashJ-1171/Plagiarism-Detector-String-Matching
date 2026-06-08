import os
import re
from src.string_matching import kmp_search, rabin_karp_search, naive_search

class PlagiarismDetector:
    def __init__(self, original_file, submitted_file):
        self.original_file = original_file
        self.submitted_file = submitted_file

    def read_file(self, filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()

    def clean_text(self, text):
        # Convert to lowercase and remove extra whitespace
        text = text.lower()
        # Remove punctuation for cleaner matching
        text = re.sub(r'[^\w\s]', '', text)
        return " ".join(text.split())

    def get_phrases(self, text, phrase_length=5):
        # Sliding window over words to create n-grams
        words = text.split()
        phrases = []
        for i in range(0, len(words) - phrase_length + 1):
            phrases.append(" ".join(words[i:i+phrase_length]))
        return phrases

    def calculate_plagiarism(self, algo='kmp'):
        original_text = self.read_file(self.original_file)
        submitted_text = self.read_file(self.submitted_file)

        cleaned_original = self.clean_text(original_text)
        cleaned_submitted = self.clean_text(submitted_text)

        # Using overlapping 5-word sequences as chunks
        phrase_length = 5
        submitted_phrases = self.get_phrases(cleaned_submitted, phrase_length)
        
        if not submitted_phrases:
            return 0, []

        match_count = 0
        matched_phrases = []

        for phrase in submitted_phrases:
            is_match = False
            if algo == 'kmp':
                is_match = kmp_search(phrase, cleaned_original)
            elif algo == 'rabin_karp':
                is_match = rabin_karp_search(phrase, cleaned_original)
            else:
                is_match = naive_search(phrase, cleaned_original)
                
            if is_match:
                match_count += 1
                matched_phrases.append(phrase)

        percentage = (match_count / len(submitted_phrases)) * 100
        return percentage, set(matched_phrases)

def main():
    print("=======================================")
    print("   Plagiarism Detector System          ")
    print("=======================================")
    
    os.makedirs("documents", exist_ok=True)
    os.makedirs("reports", exist_ok=True)

    orig_path = "documents/original.txt"
    sub_path = "documents/submitted.txt"
    
    print("Creating demo files in 'documents/' folder...")
    with open(orig_path, "w", encoding="utf-8") as f:
        f.write("Data structures and algorithms are fundamental to computer science. "
                "A hash map provides constant time complexity for insertions and lookups. "
                "String matching algorithms like KMP and Rabin-Karp are used extensively "
                "in text processing, plagiarism detection, and computational biology.")
                
    with open(sub_path, "w", encoding="utf-8") as f:
        f.write("I am writing a paper about computer science. "
                "String matching algorithms like KMP and Rabin-Karp are used extensively " # PLAGIARIZED
                "for finding text patterns. "
                "A hash map provides constant time complexity for insertions and lookups. " # PLAGIARIZED
                "This concludes my assignment.")

    detector = PlagiarismDetector(orig_path, sub_path)
    
    print("\nRunning Detection with KMP Algorithm...")
    kmp_percentage, kmp_matches = detector.calculate_plagiarism(algo='kmp')
    print(f"Plagiarism Detected: {kmp_percentage:.2f}%")
    print("Sample Matched Phrases (KMP):")
    for phrase in list(kmp_matches)[:3]:
        print(f" - '{phrase}'")

    print("\nRunning Detection with Rabin-Karp Algorithm...")
    rk_percentage, rk_matches = detector.calculate_plagiarism(algo='rabin_karp')
    print(f"Plagiarism Detected: {rk_percentage:.2f}%")
    
    # Save report
    report_path = "reports/final_report.txt"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(f"Plagiarism Report\n")
        f.write(f"-----------------\n")
        f.write(f"Algorithm Used: KMP & Rabin-Karp\n")
        f.write(f"Overall Plagiarism Score: {kmp_percentage:.2f}%\n\n")
        f.write("Matched Content Sequences:\n")
        for p in kmp_matches:
            f.write(f" -> {p}\n")
            
    print(f"\nFinal detailed report saved to {report_path}")

if __name__ == "__main__":
    main()
