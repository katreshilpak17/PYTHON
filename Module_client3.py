from  Arithmetic import Addition,Substraction 

def main():

 Value1 = int(input("Enter first NO"))

 Value2 = int(input("Enter second NO"))



 Ans = Addition(Value1,Value2)
 print("Addition is:",Ans)

 Ans = Substraction(Value1,Value2)
 print("Substraction is:",Ans)
if __name__ =="__main__":
  main()