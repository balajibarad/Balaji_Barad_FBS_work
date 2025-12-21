#WAP to check if user has entered correct userid and password.

userid = input("Enter userid: ")
password = input("Enter password: ")


if userid == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Invalid passowrd or userid")