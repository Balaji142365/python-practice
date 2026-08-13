d={}
def registration():
    global d
    while True:
        un=input("Enter name:")
        if un in d.keys():
            print("we name is already exist:")
            continue
        break
    d[un]={}
    d[un]["name"]=input("enter your name: ")
    d[un]["age"]=input("enter your age: ")
    d[un]["psd"]=input("enter your password: ")
registration()
print(d)
import main


def login():
    un = input("enter username: ")
    global d
    if un in d.keys():
        p=input("Enter password:")
        if d[un]["psd"]==p:
            print("login successful:")
            return True
        else:
            print("Wrong passwordd")
            return False
    else:
        print("invalid username:")
        return False
login()

def profile():
    global d
    un=input("Enter username: ")
    if un in d.keys():
        k=(f"username:{un}")
        name:{d[un]["name"]}
        age:{d[un]["aage"]}
        print(k)
    else:
        print("invalid username")
profile()