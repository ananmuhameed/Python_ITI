def celsius_to_fahrenheit(temp):
    return temp * (9/5) + 32

def fahrenheit_to_celsius():
    pass

def celsius_to_kelvin(temp):
    return temp + 273.15

def kelvin_to_celsius():
    pass

def convert_temperatures():
    print("""Temperature Converter
        1. Celsius to Fahrenheit
        2. Fahrenheit to Celsius
        3. Celsius to Kelvin
        4. Kelvin to Celsius """)
    
    while True:
        try: 
            choice = int(input("Choose conversion (1-4): "))
            if choice >= 1 and choice <= 4:
                break
            else:
                raise IndexError
        except ValueError:
            print('Please enter valid integer')
        except IndexError:
            print("please enter a number between 1 and 4")

    match choice:
        case 1:
            temp = float(input("Enter temperature: "))
            print(f"Temperature in Fahrenheit is {celsius_to_fahrenheit(temp):.2f}")
        case 2:
            temp = float(input("Enter temperature: "))
            print(f"Temperature in celsius is {fahrenheit_to_celsius(temp):.2f}")
        case 3:
            temp = float(input("Enter temperature: "))
            print(f"Temperature in kelvin is {celsius_to_kelvin(temp):.2f}")
        case 4:
            temp = float(input("Enter temperature: "))
            print(f"Temperature in celsius is {kelvin_to_celsius(temp):.2f}")
        case _:
            print("incorrect input")

convert_temperatures()







