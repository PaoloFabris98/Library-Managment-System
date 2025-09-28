import fileHandler
import inputManager
import struct
import menu
import optionManager

option = -1

while(option != 0):
    option = menu.menu(option)
    optionManager.optionManager(option)
