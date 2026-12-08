text=input("enter the text you want to ")
word=input("enter the word you are searching for")
text=text.lower()
word=word.lower()
find=text.find(word)
if find!=-1:
    print("word found")
else:
    print("word does not found")    