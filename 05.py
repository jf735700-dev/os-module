import os
#get current working directory
print("current dictionary:",os.getcwd())
#create a folder
folder="pythonpractice"
if not os.path.exists(folder):
    os.mkdir(folder)
    print("folder created successfully")
#list files and folders
    print("files:",os.listdir())
#check whether folder exists
    print("folder exists:",os.path.exists(folder))
#get operating system name
    print("operating system:",os.name)
