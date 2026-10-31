# b. Write a Python script to sort (ascending and descending) a dictionary by value

dictionary={
    "apple":"1",
    "mango":"3",
    "lemon":"2"

}

#ascending
print(dict(sorted(dictionary.items(),key=lambda x:x[1])))

#descending
print(dict(sorted(dictionary.items(),key =lambda x:x[1],reverse=True)))