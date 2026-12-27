# Email and Password Validation

email = input("Apna email batao: ")

if '@' in email:

    password = input("Apna password batao: ")

    if email == "campusx@gmail.com" and password == "12345":
        print("Welcome")

    elif email == "campusx@gmail.com" and password != "12345":
        print("Password Incorrect")

        password = input("Password fir se batao: ")

        if password == "12345":
            print("Welcome finally!")
        else:
            print("Still Incorrect")

    else:
        print("Incorrect credentials")

else:
    print("EMAIL GALAT HAI, SAHI LIKHO")