import random

# ASCII Art for game visuals
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# Store the visual choices in a list for easy access via index
game_images = [rock, paper, scissors]

# Step 1: Get user choice
user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

# Safety check for invalid input numbers before processing
if user_choice >= 3 or user_choice < 0:
    print("You typed an invalid number. You lose!")
else:
    # Print what the user chose
    print("You chose:")
    print(game_images[user_choice])

    # Step 2: Generate random computer choice (0, 1, or 2)
    computer_choice = random.randint(0, 2)
    print("Computer chose:")
    print(game_images[computer_choice])

    # Step 3: Determine the winner using game rules
    if user_choice == 0 and computer_choice == 2:
        print("You win!")
    elif computer_choice == 0 and user_choice == 2:
        print("You lose!")
    elif computer_choice > user_choice:
        print("You lose!")
    elif user_choice > computer_choice:
        print("You win!")
    elif computer_choice == user_choice:
        print("It's a draw!")
