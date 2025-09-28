import struct

def viewAllBooks():
    with open("library.dat","rb") as source:
        while True:
            temp = source.read(68)
            if not temp:
                break
            id, title, author, stock = struct.unpack("i30s30si", temp)
            print("-----------------------------")
            print(f"Book Id: {id}, Book Title: {title.decode()}, "
                  f"Book Author: {author.decode()}, Book Stock: {stock}")