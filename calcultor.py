class Calculator:
    def getdata(self):
        try:
            self.first_val = float(input("Enter the first value: "))
            self.second_val = float(input("Enter the second value: "))
            return True
        
        except ValueError:
            print("Please Enter correct values!")
            return False

    def getchoice(self):
        print("1. Addition \n 2. Subtraction \n 3. Multiplication \n 4. Division \n 5.Exit")
        choice = int(input("Enter your choice: "))
        return choice

    def calculation(self, value):
        match value:
            case 1:
                return self.first_val + self.second_val

            case 2:
                return self.first_val - self.second_val
            
            case 3:
                return self.first_val * self.second_val
            
            case 4:
                if(self.second_val != 0):
                    return self.first_val / self.second_val
                else:
                    print("DivideByZero error! Can not divide by zero!!")
                    return None

            case _:
                print("Invalid choice!")
                return None
            
    @staticmethod
    def printoutput(result):
        if result is not None:
            print(f"The result is {result}")


obj = Calculator()
while True:
    value = obj.getchoice()
    if value == 5:
        print("Exiting calculator...")
        exit(0)
    else:
        if obj.getdata():
            result = obj.calculation(value)
            obj.printoutput(result)