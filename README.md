MiniSearch 🔍

A simple Python-based mini search engine that searches for keywords across multiple text documents and ranks the results using TF-IDF (Term Frequency–Inverse Document Frequency).

📌 Project Overview

MiniSearch is my first Python project, developed while learning Python programming. It allows users to search for specific words across multiple text files, process the text, calculate relevance scores, and display the most relevant documents.

✨ Features

- Loads multiple text documents.
- Converts text into lowercase.
- Removes punctuation and extra spaces.
- Removes common stop words.
- Searches for keywords across documents.
- Calculates Term Frequency (TF).
- Calculates Inverse Document Frequency (IDF).
- Ranks documents using TF-IDF scores.
- Handles missing files and empty searches.

🛠️ Technologies Used

- Programming Language: Python
- Modules: "string", "math"
- Concepts: Lists, Dictionaries, Functions, File Handling, Exception Handling, Text Processing, TF-IDF.

📂 Project Structure

MiniSearch/
│
├── minisearch.py
│
├── files/
│   ├── file1.txt
│   ├── file2.txt
│   └── file3.txt
│
└── README.md

⚙️ How to Run

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder

cd MiniSearch

3. Run the Python program

python minisearch.py

4. Enter a search keyword when prompted.

🔍 Example

Enter the word you want to search: Python

File: file1.txt
TF-IDF Score: 0.25
Content: Python is an easy programming language.
-------------------

Note: The displayed score and content are illustrative; actual results depend on the documents.

📚 What I Learned

Through this project, I practised:

- Python fundamentals.
- Creating and using functions.
- Working with lists and dictionaries.
- Reading multiple text files.
- Handling file-related errors.
- Cleaning and processing text.
- Implementing keyword search.
- Understanding TF, IDF and TF-IDF.
- Sorting search results by relevance.
- Using Git and GitHub for version control.

🚀 Future Improvements

- Support searching multiple keywords.
- Improve search accuracy.
- Add a graphical user interface.
- Support more document formats.
- Explore advanced search techniques.

👩‍💻 Author

Richita Kalyani

Aspiring Software Developer | B.Tech CSE Student

---

MiniSearch is a learning project developed to strengthen my Python programming and problem-solving skills.
