import addBook
import inputManager
import viewAllaBook
import viewSpecifiedBook

def optionManager(option):
    match option:
        case 0:
            print("Goodbye!")
        case 1:
            print("Choose the Book Id.")
            id = inputManager.inputUserInt()
            print("Choose the Book Title")
            title = inputManager.inputUserStr()
            print("Choose the Book Author")
            author = inputManager.inputUserStr()
            print("Choose the Book Stock")
            stock = inputManager.inputUserInt()
            addBook.addBook(id,title,author,stock)
        case 2:
            viewAllaBook.viewAllBooks();
        case 3:
            print("Choose the Book Id you want see.")
            id = inputManager.inputUserInt()
            viewSpecifiedBook.viewSpecifiedBook(id)