class Calculator: 
    def add(self, a, b):
        return a + b
    def subtract(self, a, b):
        if a>=b:
            return a - b
        else:
            return b - a