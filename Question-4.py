class saveetha:
    def display(self, a, b, c):
        print(f"Account Number :  {a}")
        print(f"Account Name :  {b}")
        print(f"Account Balance :  {c-100}  $")
        
obj = saveetha()
a = int(input())
b = input()
c = int(input())
obj.display(a, b, c)