# b.Write a program to extract all hyperlinks (<a href="...">) from an HTML file

import re
f=open("index.html","r")
text=f.read()
print(re.findall(r"<a href=(.*?)></a>",text))
f.close()
