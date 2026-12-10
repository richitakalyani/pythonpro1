


fileslist=[
    "file1.txt",
    "file2.txt",
    "file3.txt"
]

def searchword(fcontent,word):
    if word.lower() in fcontent.lower():
        return True
    else:
        return False


word=input("enter the text")
count=0





for filename in fileslist:
    try:
        with open ("files/"+filename,"r") as file:
            content=file.read()
            if searchword(content,word):
                print("found at",filename)
                print(content)
                count=count+1


    except FileNotFoundError:
        print("the file is missing-----")
    except OSError:
        print("os error----")    

print("the total matches",count)

            