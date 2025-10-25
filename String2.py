class io2string:
    def __init__(self):
        self.str3 = ""
    def get_string(self):
        self.str3 = input("Please Enter Your String In Upper Case ")
    def print_string(self):
        print("Result is ",self.str3.lower())
    def count_str(self):
        print("The Length of the string is", len(self.str3))
obj = io2string()
obj.get_string()
obj.print_string()
obj.count_str()