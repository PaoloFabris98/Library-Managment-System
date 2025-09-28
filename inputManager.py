def inputUserInt():
    try:
        return int(input("->"))
    except Exception:
        print("Invalid choice, int only")
    
def inputUserStr():
    try:
        return str(input("->"))
    except Exception:
        print("Invalid choice, str only")