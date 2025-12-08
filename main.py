"""
algorithm to add 2 numbers
1.get value of num1 and num2 using input
2.make a variable answer with num1 + num2
3.print the answer and the question
4.stop the code
"""
num1 = int(input ("What is number 1? "))
num2 = int(input ("What is number 2? "))
answer1 = num1 + num2
print (F"{num1} + {num2} = {answer1}")
"""
algorithm to subtract 2 numbers
1.get value of num1 and num2 using input
2.make a variable answer with num1 - num2
3.print the answer and the question
4.stop the code
"""
num3 = int(input("What is number 1? "))
num4 = int(input("What is number 2? "))
answer2 = num3 - num4
print (F"{num3} - {num4} = {answer2}")

"""
algorithm to collect personal info from user
1. add a few variables all filled with inputs from the user
2. print the info
3. stop the code
"""
pd = []
name = input ("What is your name?")
age = int(input ("What is your age?"))
yggs = input ("What year group/grade/standard are you in?")
favSong = input ("What is your favourite song?")
favColour = input ("What is your favourite colour?")
countrycity = input ("Where do you live (Country and city)?")
hobbies = input ("What hobby/hobbies do you have?")
pd = [name, age, yggs, favSong, favColour, countrycity, hobbies]
print ("These are your personal details;", pd)