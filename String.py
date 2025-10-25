# Create Class 
class iostring:
    # constructor to set default value
    def __init__(self):
        self.str1 = ""
        #method to get input from the user
    def get_string(self):
        self.str1 = input("Enter Your String In Lower Case ")
        #method to print the string in uppercase
    def print_string(self):
        print("Result is",self.str1.upper())
        #call methods
obj = iostring()
obj.get_string()
obj.print_string()
