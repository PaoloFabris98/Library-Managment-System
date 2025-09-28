import inputManager

def menu(option):
    print("------------------------")
    print("what do you want to do?")
    print("0 - Exit")
    print("1 - Add Book")
    print("2 - View all Books")
    print("3 - View specified Book")
    return inputManager.inputUserInt();
    
    