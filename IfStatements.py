"""
Lara Atanasova

If Statements assignment
"""

# Checking whether a triangle can be formed by the given value for the angles
triAngle1 = int(input("Please write the first of your angles: "))
triAngle2 = int(input("Please write the your second angle: "))
triAngle3 = int(input("Please write the third angle: "))
if triAngle1 + triAngle3 + triAngle2 != 180:
    print("That is not a TRIANGLE")
else:
    print("Triangle is REAL IT IS VALID HAHAHHAH")

# Checking whether a triangle is Equilateral, Isosceles or Scalene based on its angles
if triAngle1 + triAngle3 + triAngle2 == 180:
    if triAngle1 == triAngle2 == triAngle3:
        print("Triangle is equilateral")
    elif triAngle1 == 90 or triAngle2 == 90 or triAngle3 == 90:
        print("Your triangle is a right angle triangle!")
    elif triAngle1 == triAngle2 or triAngle1 == triAngle3 or triAngle3 ==triAngle2:
        print("Triangle is Isosceles")
    elif triAngle1 != triAngle2 and triAngle1 != triAngle3 and triAngle2 != triAngle3:
        print("Triangle is a scalene triangle")
else:
    print("These angles do NOT PRODUCE A TRIANGLE")

# keeps a number from the user and generates an integer between 1 and 7 and displays the name of the weekday
userNum = int(input("Please enter a number from 1 - 7 for a corresponding day of the week: "))
if userNum == 1:
    print("Monday")
elif userNum == 2:
    print("Tuesday")
elif userNum == 3:
    print("Wednesday")
elif userNum == 4:
    print("Thursday")
elif userNum == 5:
    print("Friday")
elif userNum == 6:
    print("Saturday")
elif userNum == 7:
    print("Sunday")
else:
    print("THAT IS NOT BETWEEN 1 AND 7 YOU HEATHEN")

# read temperature in centigrade and display a suitable message according to temperature
temp = int(input("Please enter a temperature in centigrade (between -100 and 100 degrees celsius): "))
if temp < -100 or temp > 100:
    print("THAT IS NOT IN CENTIGRADE YOU IDIOT!!!!!!!!!")
elif temp < 0 and temp > -100:
    print("That is FREEZEINGGG *BRRRRR*")
elif temp > 0 and temp < 10:
    print("Very Cold weather")
elif temp > 10 and temp < 20:
    print("C-cc-c-cold weather") 
elif temp > 20 and temp < 30:
    print("The temperature is normal today")
elif temp > 30 and temp < 40:
    print("Its hot!")
elif temp >= 40:
    print("ITS VERY HOT!!")

# checking whether a character is an alphabet, digit or special character
whatAmI = input("Please enter ONE single character: ")
if whatAmI.isalpha():
    print("This character is one found in the alphabet")
elif whatAmI.isnumeric():
    print("This character is a number")
else:
    print("This is a special character!")

# reads any digit and displays corresponding word
intToWords = int(input("Please enter number to see spelling: "))
if intToWords < 0 or intToWords > 9:
    print(" THAT IS NOT A DIGIT. IT IS MULTIPLE DIGITS >:((")
elif intToWords == 0:
    print("Zero")
elif intToWords == 1:
    print("One")
elif intToWords == 2:
    print("Two")
elif intToWords == 3:
    print("Three")
elif intToWords == 4:
    print("Four")
elif intToWords == 5:
    print("Five")
elif intToWords == 6:
    print("Six")
elif intToWords == 7:
    print("Seven")
elif intToWords == 8:
    print("Eight")
elif intToWords == 9:
    print("Nine")


# My mistake... I was able to isolate each number from it's column so im keeping it! (for future reference)
# ones = intToWords % 10;
# tens = (intToWords % 100) // 10;
# hundreds = (intToWords % 1000) // 100;
# thousands = intToWords // 1000;

# if thousands == 1:
#     if hundreds == 1:
#         if tens == 1 and ones == 0:
#             print("and ten")
#         print("One hundred")
#     print("One thousand")


# reads any Month Number in integer and displays Month name
monthAsInt = int(input("Please enter a number from 1 - 12 for it's month and number: "))

if monthAsInt < 1 or monthAsInt > 12:
    print("THAT IS NOT IN THE CORRECT RANGE!! CAN'T YOU READ????")
elif monthAsInt == 1:
    print(f"January {{monthAsInt}}")
elif monthAsInt == 2:
    print(f"February {{monthAsInt}}")
elif monthAsInt == 3:
    print(f"March {{monthAsInt}}")
elif monthAsInt == 4:
    print(f"April {{monthAsInt}}")
elif monthAsInt == 5:
    print(f"May {{monthAsInt}}")
elif monthAsInt == 6:
    print(f"June {{monthAsInt}}")
elif monthAsInt == 7:
    print(f"July {{monthAsInt}}")
elif monthAsInt == 8:
    print(f"August {{monthAsInt}}")
elif monthAsInt == 9:
    print(f"September {{monthAsInt}}")
elif monthAsInt == 10:
    print(f"October {{monthAsInt}}")
elif monthAsInt == 11:
    print(f"November {{monthAsInt}}")
elif monthAsInt == 12:
    print(f"December {{monthAsInt}}")




