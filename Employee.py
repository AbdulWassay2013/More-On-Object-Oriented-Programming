class employee:
    def __init__(self):
        print("Employee Created")
    def __del__(self):
        print("Destructor Called")
def create_obj():
    print("Making Object")
    obj = employee()
    print("Function End's")
    return obj
print("Calling Create obj Function")
obj = create_obj()
print("Programme Ends")