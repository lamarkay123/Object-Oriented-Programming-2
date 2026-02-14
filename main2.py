#create da class
class Employee:
    #constructor
    def __init__(self):
        print("Emplyee Created")
    #create a destructor
    def __del__(self):
        print("Destructor Called")
#function to create the object
def create_obj():
    print("Making object...")
    ob=Employee()
    return ob #output the object of thee class
print('Calling the object')
obj=create_obj()
print("Program end...")