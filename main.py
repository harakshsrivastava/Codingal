number = 5  
count = 0


player_guess = int(input("Enter a guess from 1-50. You have 5 lives. Choose carefully: "))

while count < 5:
    count += 1   
    if count == 1:
        print("Lives left: ")
        print("❤️❤️❤️❤️❤️")
        print()
    elif count == 2:
        print("Lives left: ")
        print("❤️❤️❤️❤️")
        print()
    elif count == 3:
        print("Lives left: ")
        print("❤️❤️❤️")
        print()
    elif count == 4:
        print("Lives left: ")
        print("❤️❤️")
        print()
    elif count == 5:
        print("Lives left: ")
        print("❤️ ")
        print()
        
   
    if player_guess == number:
        print("🎉 Correct! You win!")
        break  
    else:
        
        difference = number - player_guess
        
        if difference >= 20:
            print("Hint: 🧊 ice cold")
        elif difference >= 10:
            print("Hint: 🥶 cold")
        elif difference >= 5:
            print("Hint: 🌡️ warm")
        else:
            print("Hint: 🔥 hot")
            
        
        if count < 5:
            player_guess = int(input("Wrong! Enter your next guess: "))

if count == 5:
    print(f"\nGame Over! The secret number was: {number}")
