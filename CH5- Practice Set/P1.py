# Write a program to create a dictionary of Hindi words with values as their English
# translation. Provide user with an option to look it up!

dic = {
    "Kam" : "Work",
    "Nahi" : "No",
    "Hah" : "Yes"
}
word = input("Enter the eord you want meaning of\n")
print(dic.get(word))
