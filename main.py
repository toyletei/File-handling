from pathlib import Path
import os


def readfielandfolder():
    path=Path('')
    items=list(path.rglob('*'))
    for i,items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
    try:
        readfielandfolder()
        name = input("Please tell your file name :-")
        p=Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data=input("What you want to write :-")
                fs.write(data)  
            print(f"File created successfully")
        else:
            print("This file already exist")    
    except Exception as err:
        print(f"An error occured as {err}")

def readfile():
    try:
        readfielandfolder()
        name=input("Which file you want to read?") 
        p=Path(name)
        if p.exists() and p.is_file():
            with open(p,"r") as fs:
                data=fs.read()
                print(data)

            print("File readed succesfully")
        else:
            print("The file not exist")               
    except Exception as err:
        print(f"An error occured as {err}")

def updatefile():
    try:
        readfielandfolder()
        name=input("Tell which file you want to read?")
        p=Path(name)
        if p.exists() and p.is_file():
            print("----PRESS 1 FOR CHANGING FILE NAME---- ")
            print("----PRESS 2 FOR OVERWRITING THE DATA OF FILE----")
            print("----PRESS 3 FOR APPENDING SOME CONTENT IN FILE----")

            res= int(input("Tell your response :-"))

            if res==1:
                name2=input("Tell your new file name?")
                p2=Path(name2)
                p.rename(p2)

            if res==2:
                with open(p,"w") as fs:
                    data=input("What you wnat to overwrite")
                    fs.write(data)  

            if res==3:
                with open(p,"a") as fs:
                    data=input("What you wantt to append")
                    fs.write(" "+data)

    except Exception as err:
        print(f"An error occured as {err}")

def deletefile():
    try:
        readfielandfolder()
        name=input("Which file you want to delete?")
        p=Path(name)

        if p.exists() and p.is_file():
            os.remove(name)

            print("File remove successfully")
        else:
            print("No such filr exist")
    except Exception as err:
        print(f"An error occured as {err}")            

print("-------- 1 FOR CRAEATE NEW FILE -----------")
print("-------- 2 FOR READING FILE -----------")
print("-------- 3 FOR UPDATING FILE -----------")
print("-------- 4 FOR DELETION FILE -----------")

check=int(input("Please enter response :- "))

if check==1:
    createfile()

if check==2:
    readfile()

if check ==3:
    updatefile()  

if check==4:
    deletefile()      