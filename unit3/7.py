import shutil
import os

with open("file1.txt", "w") as f:
    f.write("Hello Python")

shutil.copy("file1.txt", "file2.txt")
print("File copied")

os.makedirs("backup", exist_ok=True)
shutil.move("file2.txt", "backup/file2.txt")
print("File moved")

os.remove("file1.txt")
shutil.rmtree("backup")
print("Files deleted")
