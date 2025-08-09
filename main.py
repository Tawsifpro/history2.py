file1 = open("new.file_txt","r")
print(f"Reading 4 character only = {file1.read()}")
file1.close()

file2 = open("new.file_txt","r")
print(file2.readline())
file2.close()

file3 = open("new.file_txt","r")
for x in file3:
   print(x)
file3.close()

file4 = open("new.file_txt","r")
print(file4.readlines())
file4.close()

file5 = open("new.file_txt","r")
file6 = open("updated_file.txt","w")
for line in file5.readlines():
    if not line.startswith("Bangladesh"):
        print(line)
        file6.write(line)
file5.close()
file6.close()

file7 = open("new.file_txt","r")
file8 = open("fresh_file.txt","w")
contents = file7.readlines()
for i in range(1,len(contents)+1):

    if(i%2 == 1):
        file8.write(contents[i-1])
    else:
        pass
file7.close()
file8.close()


