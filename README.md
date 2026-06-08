# 📝 Plagiarism Detector Using String Matching Algorithms

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Data Structures](https://img.shields.io/badge/DSA-String%20Matching-orange.svg)
![Status](https://img.shields.io/badge/Status-Completed-success.svg)

## 📌 Project Overview
The **Plagiarism Detector** is a robust command-line application that analyzes two text documents to identify copied content. It implements powerful String Matching algorithms—including the Knuth-Morris-Pratt (KMP) and Rabin-Karp algorithms—to scan text for matching subsequences efficiently.

## 🎯 Problem Statement
In educational and professional environments, intellectual property theft and academic dishonesty are major concerns. Manual comparison of documents is tedious, prone to human error, and time-consuming. This system automates the process by calculating the similarity percentage and highlighting exact matches between source and submitted documents.

## 🧠 DSA Concepts Utilized
*   **String Matching (KMP):** Utilizing the LPS (Longest Prefix Suffix) array to bypass redundant comparisons, optimizing search time to $O(N + M)$.
*   **String Matching (Rabin-Karp):** Leveraging rolling hashes to quickly match strings in $O(N + M)$ average time.
*   **Sliding Window (N-Grams):** Extracting continuous phrases from texts for accurate local similarity checking.
*   **Sets / HashMaps:** Used to store and deduplicate matched phrases.

## 📁 Folder Structure
```text
Plagiarism-Detector-String-Matching/
├── documents/            # Contains original.txt and submitted.txt
├── src/                  # Core algorithms logic
│   └── string_matching.py
├── reports/              # Final plagiarism reports generated
├── main.py               # Main CLI Application
└── README.md             
```

## 🚀 How to Run
1. Clone the repository: `git clone https://github.com/yourusername/Plagiarism-Detector-String-Matching.git`
2. Navigate to the folder: `cd Plagiarism-Detector-String-Matching`
3. Run the application: `python main.py`

## 📊 Sample Output
```text
Running Detection with KMP Algorithm...
Plagiarism Detected: 68.75%
Sample Matched Phrases (KMP):
 - 'a hash map provides constant'
 - 'matching algorithms like kmp and'

Final detailed report saved to reports/final_report.txt
```

## 🎓 Learning Outcomes
*   Mastered classical string matching algorithms and their optimization over brute-force methods.
*   Gained experience with Natural Language text preprocessing (tokenization, regex cleaning).
*   Learned how rolling hashes function in practice (Rabin-Karp).
