"""Lab 1: temperaturkonvertering"""
def fahrenheit_to_celsius():                            #TempFunction
    
    t = float(input("Enter a temperature in Farenheit: "))
    c = (5/9)*(t-32)
    return c

def celsius_to_fahrenheit():                            #TempFunction
    f = float(input("Enter a temperature in Celcius: "))
    k = (9/5)*f+32
    return k
    
def Question():                                            #QuestionFunction
    while True:  
        p = input("Which program do you want to use? Press C to convert from Celsius and F to convert from Fahrenheit: ").lower()
        if p == "c":
            print(celsius_to_fahrenheit())

        elif p == "f":
            print(fahrenheit_to_celsius())
    
        else:
            print("Not a valid unit, try again:")

        s = input("Do you want to rerun the program? Press q to exit and any key to continue: ").lower()
        if s == "q":
            break
    
print("Hello, welcome to the temperature Converter!")
Question()    



