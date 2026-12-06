class Calculator: 
    def add(self, a, b):
        return a + b
    def subtract(self, a, b):
        if a>=b:
            return a - b
        else:
            return b - a
    def multiply(self, a, b):
        return a * b
    def divide(self, a, b):
        if a>=b:
            return a/b
        else:
            return b/a
        
ob = Calculator()
print(ob.add(10, 5))