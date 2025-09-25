class Calculator:
    def add(self,x,y):
        return x+y

def new_add(self,x,y):
    return x+y+1

Calculator.add = new_add   # patching is being done
calc = Calculator()

print(calc.add(4,5))

