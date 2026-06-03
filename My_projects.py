def import_game():
 import random

 def level_1():
    number = random.randint(1,10)
    attempts = 0
    print("Welcome to the game")
    print("Level 1: Guess a number from 1 to 10")

    while True:
       guess = int(input("Enter your guess: "))
       attempts += 1
       if guess < number:
         print("Your guess is too low")
       elif guess > number:
         print("Your guess is too high")
       elif guess < 1 or guess > 10:
         print("Guess a number from 1 to 10!!!")
       else:
         print("You guessed correctly")
         print("Attempts: " + str(attempts))
         return

 def level_2():
    number = random.randint(1,100)
    attempts = 0
    print("Level 2: "+"Guess a number from 1 to 100")
    while True:
       guess = int(input("Enter your guess: "))
       attempts += 1
       if guess < number:
         print("Your guess is too low")
       elif guess > number:
         print("Your guess is too high")
       elif guess < 1 or guess > 100:
         print("Guess a number from 1 to 100!!!")

       else:
         print("You guessed correctly")
         print("Attempts: " + str(attempts))
         return

 def level_3():
    number = random.randint(1,1000)
    attempts = 0
    print("Level 3: "+"Guess a number from 1 to 1000")
    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1
        if guess < number:
          print("Your guess is too low")
        elif guess > number:
            print("Your guess is too high")
        elif guess < 1 or guess > 1000:
           print("Guess a number from 1 to 1000!!!")
        else:
           print("You guessed correctly")
           print("Attempts: " + str(attempts))
           return

 def start_game():
    print("🎮 Game started!")
    level_1()
    level_2()
    level_3()
    print("🎮🏆 You finished all levels!")

 while True:
   print("\nGame started")
   print("=== MENU ===")
   print("1 - Start game")
   print("2 - Exit")

   choice = int(input("Choose option: "))
   if choice == 1:
     start_game()
     break
   elif choice == 2:
     print("Go away")
     break
   else:
     print("Invalid option")
     print(67)

