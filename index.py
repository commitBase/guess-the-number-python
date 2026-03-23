#Adivina numero al azar
import random

print("In this console application you must guess the number chosen by the computer in a maximum of 3 attempts and with different levels of difficulty")
print("Well, for now is only one nivel: easy.")
print("Do you wanna continue? ")
print("1 -> Yes\n2 -> No")

answer = input("enter answare\n")
if(answer == "1"):
    print("Okay, wellcome to this game\nYou have to guess a number between 1 and 5 in 5 rounds.")
    arr = [1,2,3,4,5]
    
    counter = 1
    select = arr[random.randint(0,4)]
    while counter <=3:

        answer1 = input("Enter the number between 1 and 5\n")
        answer1 = int(answer1)
        if(answer1 == select):
            print(f"Great!! The number is: {select}\n")
            print("Second fase:")
            break
        else:
            if(counter == 3):
                print(f"Game is over. {counter}/3")
                break
            else:
                print(f"No bro, try again {counter}/3")
        counter += 1


    
    
    
    
    
