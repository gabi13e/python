
def celsuis_to_fahrenheit(args):
    fahrenheit = (args * 9/5) + 32
    return fahrenheit
    

user_input = input ("Enter the temperature in Celsius: ")
number = int(user_input)

converted_celsius = celsuis_to_fahrenheit(number)
print( number, "degrees Celsius is equal to", converted_celsius, "degrees Fahrenheit.")