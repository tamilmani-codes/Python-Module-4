class sec:
    
    def setvalues(self, a, b):
     
        while True:
            c = int(input())
            if c == 0:
                print("Exiting!")
                break
            
            elif c == 1:
                print(f"Result:  {a%b}")
                
            elif c == 2:
                print(f"Result: {a/b : g}")
        
            else:
                print("invalid choice")
        
        
obj = sec()
a = int(input())
b = int(input())
obj.setvalues(a, b)