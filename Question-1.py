a=int(input())
b=int(input())
try:
    result=a/b
    print(result)
except ZeroDivisionError:
     print("You can't divide with 0")