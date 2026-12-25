username = input("Please enter your username: ")

if len(username) > 12 or not username.find(" ") == -1 or username.isalpha() == 1:
    print("Username is Invalid")
else:
    print("Username is Valid")

