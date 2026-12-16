'''Ask for a name and say hello to that person.
Ask for two numbers and add them.
Ask for your age and print your age next year.
Make a function double(n) that returns the number times 2.
Remove extra spaces from a name and give it capital letters. (Hint: strip() and title())'''

1
name = input("What is your name? ")
print("Hello,", name)

2
a = int(input("Enter a number :"))
b = int(input("Enter a number : "))
print( a + b )

3
age = int(input("Enter your age: "))
print("Next year your age will be : ", age + 1)

4
def double(n):
    return n * 2

print(double(int(input("Enter your number :"))))

5
name = input("Enter your name: ")
print(name.strip().title())