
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
    word_count={}
    word=process_text(word)
    for filename,content in documents.items():
        content=process_text(content)
        count=content.split().count(word)

        if count>0:
            word_count[filename]=count

    return word_count

def rank_document(word_count):
    
    revelance_scores=sorted(word_count.items(),key=lambda item:item[1],reverse=True)




    return revelance_scores

def display_results(documents,revelance_scores):
    if len(revelance_scores)==0:
        print("no matching documents")
    else:
        for filename,score in revelance_scores:
            print("filename",filename)         
            print("score",score)
            print("content",documents[filename])


#main          
documents=load_document()

word=input("enter the word you want to search")

word_counts=search_word(documents,word)

revelance_scores= rank_document(word_counts)


display_results(documents,revelance_scores)
