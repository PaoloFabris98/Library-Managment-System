import struct

def viewSpecifiedBook(index):
    with open("library.dat","rb") as source:
        source.seek(0,0)
        RECORD_SIZE = 68
        source.seek(index * RECORD_SIZE)
        temp = source.read(RECORD_SIZE)
        id, title, author, stock = struct.unpack("i30s30si", temp)
        print("-----------------------------")
        print(f"Book Id: {id}, Book Title: {title.decode()}, "
                  f"Book Author: {author.decode()}, Book Stock: {stock}")