#regex validation
import re
def val_email(email):
    return re.fullmatch(r' .+@.+\..+', email)
def val_mobile(mobile):
    return re.fullmatch(r'^[6-9]\d{9}$', mobile)
def val_password(password):
    if(len(password))<8:
        return False
    has_upper=False
    has_lower=False
    has_digit=False
    has_special=False

    for ch in password:
        if ch.isupper():
            has_upper=True
        elif ch.islower():
            has_lower=True
        elif ch.isdigit():
            has_digit=True
        elif ch in "@$!%*?&":
            has_special=True
    return has_upper and has_lower and has_digit and has_special

def main():
    print("Regex validation ")

    email= input("enter email: ").strip()
    if not email:
        print("Email should not be empty")
    elif val_email(email):
        print("valid email")
    else:
        print("invalid email")
    mobile=input("Enter mobile number:").strip()
    if not mobile:
        print("mobile should not be empty")
    elif val_mobile(mobile):
        print("valid mobile number")
    else:
        print("invalid mobile number")
    password=input("Enter password:").strip()
    if password == "":
        print("Password cannot be empty")
    elif val_password(password):
        print("correct password")
    else:
        print("incorrect password")
        print("password should contain:")
        print("one uppercase")
        print("one lowercase")
        print("one digit")
        print("one special character")

if __name__ == "__main__":
    main()
