import os

print("science notes")
with open("science-notes.txt","r") as f:
    for line in f:
        print(line.strip())
print()

print("word count")
with open("mathes-notes.txt","r") as f:
    for line in f:
        word=line.split()
        print(len(word)," words ->",line.strip())
print()

print("merging files")
if os.path.exists("all-notes.txt"):
    print("file already exists-overwritting")
else:
    print("file not found-creating 1")

content=""
with open("science-notes.txt","r") as f:
    content+="science notes\n"
    content+=f.read() + "\n"
with open("mathes-notes.txt","r") as f:
    content+="mathes notes\n"
    content+=f.read() + "\n"
with open("all-notes.txt","w") as out:
    out.write(content)