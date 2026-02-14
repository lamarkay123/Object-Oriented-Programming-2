#create class
class IOString():
    #constructor set the values to the vars
    def __init__(self):
        #assign a blank value to my var
        self.strl=""
    #method get input from user
    def get_input(self):
        self.strl=input("Enter String:") #accessed strl from con, assigned it
        #method print the string u.c
    def print_string(self):
                print("Result:",self.strl.upper())#accessed strl and converted it to u.c
#Object-execute the methods in the class
ob=IOString()
ob.get_input()
ob.print_string()            