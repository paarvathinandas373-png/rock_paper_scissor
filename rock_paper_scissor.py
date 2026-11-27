import random
choice = ["Rock","Paper","Scissor"]
computer_score=0
user_score=0
while True:
    user_choice = input("Enter you choice: ").lower()
    computer_choice =random.choice(choice)
    computer_choice = computer_choice.lower()
    if user_choice == computer_choice:
        print("It's a tie!")
    elif user_choice == "rock" and computer_choice == "scissor":
        user_score += 1
        print("You Win!")
    elif user_choice == "scissor" and computer_choice == "rock":
        computer_score += 1
        print("You Lose!")  
    elif user_choice == "paper" and computer_choice == "scissor":
        computer_score += 1
        print("You Lose!") 
    elif user_choice == "scissor" and computer_choice == "paper":
        user_score += 1
        print("You Win!")             
    elif user_choice == "rock" and computer_choice == "paper":
            computer_score += 1
            print("You Lose!")
    elif user_choice == "paper" and computer_choice == "rock":
            user_score += 1
            print("You Win!")  
    else:
        print("Invalid input! Try again.")
    print("Score -> You:", user_score, "| Computer:", computer_score)    
    question = input("Do you wanna play again? (yes/no): ")
    if question == "no":
        break
print("Game over! Final score -> You:", user_score, "| Computer:", computer_score)    