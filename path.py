from pathlib import Path
#this creates a new path or check if it exists

path = Path("ecommerce")
print(path.exists())
# pathn = Path("ecommerce1")
# print(pathn.rmdir())

# if you want to search for all the files in the current directory use glob

pathm = Path()

#use this to iterate through all the files in the directory to find all python files
for files in pathm.glob('*.py'):
     print(files)
