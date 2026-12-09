#text=input("enter the text you want to ")
#word=input("enter the word you are searching for")
#ext=text.lower()
#word=word.lower()
#find=text.find(word)
#if find!=-1:
 #   print("word found")
#else:
 #   print("word does not found")    

documents=[
    "i love python",
    "actually i do want to learn python",
    "this used in my future "
]

def search_word(linesentence,word):
    if word in linesentence:
        return True
    else:
        return False

word=input('enter the word you want to search')
count=0    

for sentence in documents:
    if search_word(sentence,word):
        print("found",sentence)
        count+=1


print("the total sentences in the documents ",count)
