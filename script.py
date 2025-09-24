age = int(input("Enter your age:"))

if age == 16:
    print("your age is 16")

else:
    print ("your age is not 16")

    print()

    if age == 17:
        print ("your age is 17")

print()
print ("Congrats")



favorite_color = input("Enter favorite color:")

if favorite_color == "red":
    print ("your favorite color is red")
else:
    print ("Red is not your favorite color")
if favorite_color != "red":
    print ("Red is not your favorite color")
else:
    print ("Red is your favorite color")

age = int(input("Enter your age:"))

if age == 18:
    print ("you are old enough to vote")

else:
    print ("You are not old enough to vote")




# SELF-GUIDED COMPONENT (20 minutes - Independent work)

print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 90 or above")
print("  B: 80-89")
print("  C: 70-79")
print("  F: below 70")
print()

# TODO: Create a variable called 'grade' and assign it a number (try 85 first)
# TODO: Write an if statement to check if grade >= 90, print "You got an A!"
# TODO: Add an else statement
# TODO: Inside the else, write another if to check if grade >= 80, print "You got a B!"
# TODO: Add another else statement
# TODO: Inside that else, write another if to check if grade >= 70, print "You got a C!"
# TODO: Add a final else statement that prints "You got an F."
# TODO: Test your code with different grade values: 95, 83, 76, 65

grade = 85
if grade >= 90:
    print (" You got an A")
else:
    if grade >= 80:
        print ("you go a B")
    else:
        if grade >= 70:
            print ("you got a C")
        else:
           print ("You got an F")

