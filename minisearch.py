
import string

fileslist=[
    "file1.txt",
    "file2.txt",
    "file3.txt"
]

documents={}


def load_document():

    for filename in fileslist:
        try:
            with open ("files/"+filename,"r") as file:
                content=file.read()
                documents[filename]=content

        except FileNotFoundError:
            print("the file is missing-----")
        except OSError:
            print("os error----")  

    return documents     




def process_text(text):

    text=text.strip()
    text=text.lower()

    for symbol in string.punctuation:
        text=text.replace(symbol,"")

    return text





def search_word(documents,word):
    results=[]
    word=process_text(word)
    for filename,content in documents.items():
        content=process_text(content)
        if word.lower() in content:
           results.append(filename)
    return results       

def display_results(documents,results):
    if len(results)==0:
        print("no matching documents")
    else:
        for filename in results:
            print("file",filename)
            print("contents",documents[filename])  

            print("total matches",len(results))  

documents=load_document()

word=input("enter the word you want to search")

results=search_word(documents,word)

display_results(documents,results)

