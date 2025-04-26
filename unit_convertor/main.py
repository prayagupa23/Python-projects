# importing the modules
import length as l
import temperature as t
import weight as w

print("-----UNIT CONVERTOR-----")
print("1.Meter to KM,CM,MM\n2.Celcius to Fahrenheit\n3.Fahrenheit to Celcius\n4.KG to Grams,Pounds\n")
choice= int(input("Enter your choice: "))

# matching the choice of the user
match(choice):
    case 1:
        m=float(input("Enter meter value: "))
        print("Meter to KM,CM,MM respectively: ",l.MeterToParameters(m))
    case 2:
        c=float(input("Enter temperature(in celcius): "))
        print("Celcius to Fahrenheit: ",t.CelToFahren(c))
    case 3:
        f=float(input("Enter temperature(in fahrenheit): "))
        print("Fahrenheit to Celcius: ",t.FahrenToCel(f))
    case 4:
        kg= float(input("Enter KG value: "))
        print("KG to Grams, Pounds respectively: ",w.KgToGramsAndPounds(kg))
    case _:
        print("Enter a valid choice!")
print("\nProgram executed successfully.")