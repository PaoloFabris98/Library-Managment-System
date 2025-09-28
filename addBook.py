import struct

def addBook(id,title, author,stock):
    temp = struct.pack("i30s30si",id,title.encode(),author.encode(),stock)
    with open("library.dat", "ab") as source:
        source.append(temp)