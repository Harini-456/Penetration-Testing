def password_strength_checker():
    pwd = input("\nEnter password: ")

    if len(pwd) >= 8:
        print("Strong password")
    else:
        print("Weak password")
