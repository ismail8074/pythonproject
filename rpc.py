import random
choices = ["rock","paper","scissors"]
user_score = 0
computer_score = 0

print("🎮 Rock Paper Scissors Game")
while True:
    user_choice = input("\n Enter rock, paper, or scissors (or 'exit') : ").lower()
    if user_choice == exit:
        break
    if user_choice not in choices:
        print("❌ Invalid choice")
        continue
    computer_choice = random.choice(choices)
    print(f"computer chose : {computer_choice}")
    if user_choice == computer_choice:
        print("🤝 Tie")
    elif  (user_choice == "rock" and computer_choice == "scissors") or \
        (user_choice == "paper" and computer_choice == "rock") or \
            (user_choice == "scissors" and computer_choice == "paper"):
        print("🎉 YOU WIN")
        user_score += 1
    else:
        print("😔😞 YOU LOSE")
        computer_score += 1

    print(f"Score --> you : {user_score} | computer : {computer_score}")
print("\n Final Score")
print(f"you : {user_score} | computer : {computer_score}")
print("Thanks for playing...")
