try:
  a = int(input("enter the frist number: "))
  b = int(input("enter the second number: "))
  
  print("what kind of operation you do first: \n press + for addition: \n press - for subtraction \n press * for multiplication \n press / for divide")
  
  o = input("enter the operation: ")
  
  match o:
    
    case "+":
      print(f"the result is {a+b}")
    case "-":
      print(f"the result is {a-b}")
    case "*":
      print(f"the result is {a*b}")
    case "/":
      print(f"the result is {a/b}")
      
    
    
    
except Exception as e:
  print("enter the correct value")
