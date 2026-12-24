temp = float(input("Enter temperature: "))
unit = input("Enter unit (C or F): ")
if unit == "C" or unit == "c":
  result = (temp *9/5) + 32
  print("Temperature in Fahrenheit:", round(result, 2))
elif unit == "F" or unit == "f":
  result = (temp - 32) *5/9
  print("Temperature in Celsius:", round(result, 2))
else:
  print("invalid unit.please enter C or F")
             
