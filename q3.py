def create_password(password):
    def check(other_password):
        if password == other_password:
             print("Access Granted")
        else:
             print("Access Denied")
    return check
a=create_password("Sbalaji12")
a("Sbalaji12")