import os
import string
import math


documents = {}


# 1. Load documents dynamically
def load_document():

    documents.clear()

    # Get main.py location
    base_dir = os.path.dirname(os.path.abspath(__file__))

    folder_names = input(
        "Enter folder names separated by commas: "
    )

    folder_names = folder_names.split(",")

    for folder in folder_names:

        folder = folder.strip()

        # Get complete folder path
        if not os.path.isabs(folder):
            folder = os.path.join(base_dir, folder)

        if not os.path.isdir(folder):

            print("Folder does not exist:", folder)
            continue

        print("\nSearching folder:", folder)

        # Search main folder and subfolders
        for root, dirs, files in os.walk(folder):

            for filename in files:

                if filename.lower().endswith(".txt"):

                    filepath = os.path.join(root, filename)

                    try:

                        with open(filepath, "r", encoding="utf-8") as file:

                            content = file.read()

                            documents[filepath] = content

                            print("Loaded:", filepath)

                    except (OSError, UnicodeDecodeError):

                        print("Unable to read:", filepath)

    return documents


# 2. Process text
def process_text(text):

    text = text.strip()
    text = text.lower()

    for symbol in string.punctuation:

        text = text.replace(symbol, "")

    text = text.split()

    stop_words = [
        "the", "is", "and", "a", "an",
        "in", "to", "of", "for"
    ]

    filtered_text = []

    for word in text:

        if word not in stop_words:

            filtered_text.append(word)

    return filtered_text


# 3. Search documents and calculate TF
def search_docs(documents, search_word):

    word_count = {}

    search_word = process_text(search_word)

    if len(search_word) == 0:

        return word_count

    search_word = search_word[0]

    for filename, content in documents.items():

        content = process_text(content)

        count = content.count(search_word)

        if count > 0 and len(content) > 0:

            tf = count / len(content)

            word_count[filename] = tf

    return word_count


# 4. Rank documents using TF-IDF
def rank_document(documents, word_count, search_word):

    search_word = process_text(search_word)

    if len(search_word) == 0:

        return []

    search_word = search_word[0]

    total_docs = len(documents)

    doc_frequency = 0

    for content in documents.values():

        content = process_text(content)

        if search_word in content:

            doc_frequency += 1

    if doc_frequency == 0 or total_docs == 0:

        return []

    idf = math.log(total_docs / doc_frequency)

    ranked_results = []

    for filename, tf in word_count.items():

        tf_idf = tf * idf

        ranked_results.append((filename, tf_idf))

    ranked_results = sorted(
        ranked_results,
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_results


# 5. Display results
def display_results(documents, ranked_results):

    if len(ranked_results) == 0:

        print("\nNo matching documents found.")

    else:

        print("\n========== SEARCH RESULTS ==========")

        for filename, score in ranked_results:

            print("\nFilename:", filename)

            print("TF-IDF Score:", round(score, 4))

            print("Content:", documents[filename])

            print("------------------------------------")


# 6. Main function
def main():

    print("===================================")
    print("   DYNAMIC DOCUMENT SEARCH ENGINE")
    print("===================================")

    documents = load_document()

    if len(documents) == 0:

        print("\nNo documents available.")
        return

    print("\nTotal documents loaded:", len(documents))

    search_word = input(
        "\nEnter the word you want to search: "
    )

    word_count = search_docs(documents, search_word)

    ranked_results = rank_document(
        documents,
        word_count,
        search_word
    )

    display_results(documents, ranked_results)


# Program execution
if __name__ == "__main__":

    main()
import string
import math

fileslist = [
    "file1.txt",
    "file2.txt",
    "file3.txt"
]

documents = {}


# 1. Load documents
def load_document():

    for filename in fileslist:
        try:
            with open("files/" + filename, "r") as file:
                content = file.read()
                documents[filename] = content

        except FileNotFoundError:
            print("The file is missing:", filename)

        except OSError:
            print("OS error:", filename)

    return documents


# 2. Process text
def process_text(text):

    text = text.strip()
    text = text.lower()

    for symbol in string.punctuation:
        text = text.replace(symbol, "")

    text = text.split()

    fil_text = []

    stop_words = [
        "the", "is", "and", "a", "an",
        "in", "to", "of", "for"
    ]

    for word in text:
        if word not in stop_words:
            fil_text.append(word)

    return fil_text


# 3. Search documents and calculate TF
def search_docs(documents, search_word):

    word_count = {}

    search_word = process_text(search_word)

    if len(search_word) == 0:
        return word_count

    search_word = search_word[0]

    for filename, content in documents.items():

        content = process_text(content)

        count = content.count(search_word)

        if count > 0:
            tf = count / len(content)
            word_count[filename] = tf

    return word_count


# 4. Rank documents using TF-IDF
def rank_document(documents, word_count, search_word):

    search_word = process_text(search_word)

    if len(search_word) == 0:
        return []

    search_word = search_word[0]

    total_docs = len(documents)

    doc_frequency = 0

    for content in documents.values():

        content = process_text(content)

        if search_word in content:
            doc_frequency += 1

    if doc_frequency == 0:
        return []

    idf = math.log(total_docs / doc_frequency)

    ranked_results = []

    for filename, tf in word_count.items():

        tf_idf = tf * idf

        ranked_results.append((filename, tf_idf))

    ranked_results = sorted(
        ranked_results,
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_results


# 5. Display results
def display_results(documents, ranked_results):

    if len(ranked_results) == 0:
        print("No matching documents")

    else:
        for filename, score in ranked_results:

            print("Filename:", filename)
            print("TF-IDF score:", score)
            print("Content:", documents[filename])
            print("------------------------")


# MAIN FUNCTION

documents = load_document()

search_word = input("Enter the word you want to search: ")

word_count = search_docs(documents, search_word)

ranked_results = rank_document(
    documents, word_count, search_word
)

display_results(documents, ranked_results)
