num = int(input())

fact = 1
for i in range(1, num+1):
    fact = fact * i
    
print(f"Factorial of the given number {num} is {fact}")