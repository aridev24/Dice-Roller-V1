
import random



while True:

    try:
        sides = int(input("How many sides should the dice have? "))
    except ValueError:
        print("Please Only Enter a Vaild Positive Number!")
        continue


    if sides >= 1 :
        break
    else:
        print("Please Enter a Vaild Positive Number!")
        continue


while True:

    roll = input("Roll Dice? yes/no: ").lower()

    if roll == "yes":

        dice = random.randint(1,sides)
        print(f"You Roll: {dice}")



    elif roll == "no":
        print("Ok bye")
        break

    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
        continue