from pathlib import Path
import os # imported for delete

print(f"Press 1 : CreateFile")
print(f"Press 2 : ReadFile")
print(f"Press 3 : UpdateFile")
print(f"Press 4 : DeleFile")

#functional programming defining all fn to out program  

#file reading in Python later called below in functions
def readFileandFolder():
    path=Path('')
    items = list(path.rglob('*')) # recursive globe fn used to read all files of same folder
    for i,items in enumerate(items):
        print(f"{i+1} : {items}")

def createFile():
    try:    
        readFileandFolder() # fCall 
        fname=input(f"Enter file name- ")
        if not p.exists and p.is_file(): #not already present and should be file
            p=Path(fname)
            with open(p,"w") as fs:
                data = input(f"Enter what you want to write in file")
                fs.write(data)
                print(f"File created successfully")
        else: 
            print(f"File with this name already exists in directory")    
    except Exception as err:
        print(f"Error occured {err}")        

def readFile():
    try:    
        readFileandFolder() # fCall
        fname=input(f"Which file want to read")
        p=Path(fname)
        if p.exists and p.is_file():
            with open(p,'r') as fs:
                data == fs.read()
                print(data)
                print(f"File read successfully")
        else: 
            print(f"FIle doess not exist") 
    except Exception as err: 
        print(f"Error occured {err}")        

def updateFile():
    try:
        fname=input(f"Whcih filw wan to update")
        p=Path(fname)
        if p.exists and p.is_file():
            print(f"Press 1 for name changing")
            print(f"Press 2 for overriding data of your file")
            print(f"Press 3 appendinf content in file")

            result=int(input(f"tell your repsonse"))
            
            if result==1:
                newfname = input(f"what is your new file name")
                p2=Path(newfname)
                p.rename(p2)
            if result==2:
                with open(p,'w') as fs:
                    data= input(f"tell content to be written as this will override the data")
                    fs.write(data)
            if result==3:
                data= input(f"tell content to append in file")
                fs.write(data)
    except Exception as err: 
        print(f"Error occured {err}")           

def deleteFile():
    try:
        readFileandFolder()

        fname=input(f"Which file wan to delete")
        p=Path('')
        if p.exists() and p.is_file():
            # p.rmd
            os.remove(fname)
            print(f"File deleted successfully")
        else: print(f"No such file exist")    
    
    except Exception as err: 
        print(f"Error occured {err}")  


# start 
resp = int(input("User let know response:"))
if resp==1:
    createFile()
if resp==2:
    readFileandFolder() 
if resp==3:
    updateFile()   
if resp==4:
    deleteFile()        

"""
Insights form project: 
1. CRUD operations over files
2. Functional approach/programing mastery (!imperative approach) 
"""           

# Now head over to Appraoch3 : OOPS appraoch 