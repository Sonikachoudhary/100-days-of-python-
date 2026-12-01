age = int(input("Enter your Age: "))

if age >= 18:
    print("You are an Adult")
else:
    print("You are a Minor")

    marks = int(input("Enter your Marks: "))

    if marks >= 90:
        print("Grade A++")
    elif marks >= 75:
        print("Grade A+")
    elif marks >= 60:
        print("Grade A")
    else:
        print("Grade A-")
number = int(input("Enter a Number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
