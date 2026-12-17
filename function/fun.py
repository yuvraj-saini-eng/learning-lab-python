import random

def roll_dice():
    roll= random.randint(1,6)
    print(f"You rolled at {roll}")


def throw_dice():
    roll_dice()
    roll_dice()


def start_game():
    print()
    print("Welcome to the Game!")


def game():
    start_game()
    throw_dice()
game()


# parameter

def greet(name, unread_messages):
    print(f"Hey {name}. u've {unread_messages} new messages.")
greet("Yuvraj", 12)


def add_number(num1,num2):
    return num1+num2

num1= int(input("Enter a num1: "))
num2= int(input("Enter a num2: "))
Both=add_number(num1,num2)
print(Both)
