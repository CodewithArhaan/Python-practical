# b. Write a program to perform basic file operations on text files and binary files


#text files

#write text file

f=open("sample.txt","w")
f.write("hello")
f.close()

#reading text file

f=open("sample.txt","r")
print(f.read())
f.close()

#appending text file
f=open("sample.txt","a")
f.write("I am a file")
f.close()


#binary files

#writing binary file

f=open("sample.bin","wb")
f.write(b"hello binary")
f.close()

#reading binary file

f=open("sample.bin","rb")
print(f.read())
f.close()

#appending binary file

f=open("sample.bin","ab")
f.write(b"file")
f.close()