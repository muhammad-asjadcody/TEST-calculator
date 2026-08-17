def calculator(num1, num2):
  return 
print("===CALCULATOR===")
try:
 num1 = float(input("First number: "))
 num2 = float(input("Second number: "))
 funcion = ["subtract", "add", "multiply", "divide"]
 result = str(input("what do you want to do with the numbers?"))
 if result != "subtract" and result != "add" and result != "multiply" and result !=  "divide":
    print("uh oh, not a valid function!")
 else:
    pass
except ZeroDivisionError:
  print("you cant devide with zero!")
except ValueError:
  print("thats not a number!")
if result == "add":
  total_add = num1  num2
  print(f"{num1}")
  









