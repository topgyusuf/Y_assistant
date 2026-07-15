import random
def number_game():
    def level_1():
        number = random.randint(1, 10)
        attempts = 0

        print("Level 1: Guess number 1-10")

        while True:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 10:
                print("Out of range!")
            elif guess < number:
                print("Too low")
            elif guess > number:
                print("Too high")
            else:
                print("Correct!")
                print("Attempts:", attempts)
                break

    def level_2():
        number = random.randint(1, 100)
        attempts = 0

        print("Level 2: Guess number 1-100")

        while True:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Out of range!")
            elif guess < number:
                print("Too low")
            elif guess > number:
                print("Too high")
            else:
                print("Correct!")
                print("Attempts:", attempts)
                break

    def level_3():
        number = random.randint(1, 1000)
        attempts = 0

        print("Level 3: Guess number 1-1000")

        while True:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 1000:
                print("Out of range!")
            elif guess < number:
                print("Too low")
            elif guess > number:
                print("Too high")
            else:
                print("Correct!")
                print("Attempts:", attempts)
                break

    def start_game():
        print("🎮 Game started!")
        level_1()
        level_2()
        level_3()
        print("🏆 You finished all levels!")
        again = input("Do you want to play again? (y/n): ")
        if again == "y":
            number_game()

    while True:
        print("\n=== MENU ===")
        print("1 - Start game")
        print("2 - Exit")

        choice = input("Choose option: ")

        if choice == "1":
            start_game()
            break
        elif choice == "2":
            print("Bye")
            break
        else:
            print("Invalid option")


def play_game():
    choices = ["rock", "scissors", "paper"]

    print("Game: Rock🪨-Paper📄-Scissors✂️")
    print("Write: Rock/Paper📄/Scissors✂️")
    print("To quit: exit🪨")

    while True:
        user = input("\nYour choose: ").lower()

        if user == "exit":
            print("Goodbye!")
            break

        if user not in choices:
            print("Error! Write: Rock/Paper/Scissors")
            continue

        bot = random.choice(choices)

        print("Bot choose:", bot)

        if user == bot:
            print("Draw 🤝")
        elif (
            (user == "rock" and bot == "scissors") or
            (user == "scissors" and bot == "paper") or
            (user == "paper" and bot == "rock")
        ):
            print("You win! 🎉🏆")
        else:
            print("You lose! 😢💔")


import tkinter as tk

def square_game():
    time_left = [30]
    score = [0]
    best_score = [0]
    running = [True]

    root = tk.Tk()
    root.title("Square Game")
    root.geometry("500x500")
    root.configure(bg="#222222")

    canvas = tk.Canvas(
        root,
        width=500,
        height=400,
        bg="#333333",
        highlightthickness=0
    )
    canvas.grid(row=1, column=0, columnspan=5)

    good_square = canvas.create_rectangle(
        100, 100, 150, 150,
        fill="green"
    )

    bad_square = canvas.create_rectangle(
        200, 200, 250, 250,
        fill="red"
    )

    gold_square = canvas.create_rectangle(
        300, 300, 350, 350,
        fill="gold"
    )

    canvas.itemconfigure(gold_square, state="hidden")

    score_label = tk.Label(
        root,
        text="Score: 0",
        bg="#222222",
        fg="white"
    )
    score_label.grid(row=0, column=0)

    time_label = tk.Label(
        root,
        text="Time: 30",
        bg="#222222",
        fg="white"
    )
    time_label.grid(row=0, column=1)

    best_label = tk.Label(
        root,
        text="Best: 0",
        bg="#222222",
        fg="white"
    )
    best_label.grid(row=0, column=2)

    def animate_square(square, target_x, target_y):
        x1, y1, x2, y2 = canvas.coords(square)

        dx = (target_x - x1) / 20
        dy = (target_y - y1) / 20

        def step(count):
            if count > 0:
                canvas.move(square, dx, dy)
                root.after(15, lambda: step(count - 1))

        step(20)

    def move_good():
        x = random.randint(0, 450)
        y = random.randint(0, 350)
        animate_square(good_square, x, y)

    def move_bad():
        x = random.randint(0, 450)
        y = random.randint(0, 350)
        animate_square(bad_square, x, y)

    def show_gold():
        if not running[0]:
            return

        x = random.randint(0, 450)
        y = random.randint(0, 350)

        canvas.coords(gold_square, x, y, x + 50, y + 50)
        canvas.itemconfigure(gold_square, state="normal")

        root.after(1000, hide_gold)

    def hide_gold():
        canvas.itemconfigure(gold_square, state="hidden")

        if running[0]:
            root.after(random.randint(3000, 8000), show_gold)

    def click_good(event):
        if not running[0]:
            return

        score[0] += 1
        score_label.config(text=f"Score: {score[0]}")
        move_good()

    def click_bad(event):
        if not running[0]:
            return

        score[0] -= 1
        score_label.config(text=f"Score: {score[0]}")
        move_bad()

    def click_gold(event):
        if not running[0]:
            return

        score[0] += 5
        score_label.config(text=f"Score: {score[0]}")
        hide_gold()

    canvas.tag_bind(good_square, "<Button-1>", click_good)
    canvas.tag_bind(bad_square, "<Button-1>", click_bad)
    canvas.tag_bind(gold_square, "<Button-1>", click_gold)

    def countdown():
        if not running[0]:
            return

        if time_left[0] > 0:
            time_left[0] -= 1
            time_label.config(text=f"Time: {time_left[0]}")
            root.after(1000, countdown)
        else:
            running[0] = False
            time_label.config(text="Game Over")

            if score[0] > best_score[0]:
                best_score[0] = score[0]

            best_label.config(text=f"Best: {best_score[0]}")

    def restart_game():
        running[0] = True
        time_left[0] = 30
        score[0] = 0

        score_label.config(text="Score: 0")
        time_label.config(text="Time: 30")

        move_good()
        move_bad()

        canvas.itemconfigure(gold_square, state="hidden")
        root.after(random.randint(3000, 8000), show_gold)

        countdown()

    restart_btn = tk.Button(
        root,
        text="Restart",
        bg="#444444",
        fg="white",
        command=restart_game
    )
    restart_btn.grid(row=0, column=3)

    def exit_game():
        root.destroy()

    exit_btn = tk.Button(
        root,
        text="Exit",
        bg="#aa2222",
        fg="white",
        command=exit_game
    )
    exit_btn.grid(row=0, column=4)

    move_good()
    move_bad()

    root.after(random.randint(3000, 8000), show_gold)

    countdown()

    root.mainloop()

def xo_game():
    root = tk.Tk()
    root.geometry("400x400")
    root.title("XO game")

    turn = "X"
    game_over = False

    def check_win():
        nonlocal game_over

        if (button_1["text"] == button_2["text"] == button_3["text"]
                and button_1["text"] != ""):
            print(button_1["text"], "wins!")
            game_over = True

        elif (button_1["text"] == button_4["text"] == button_7["text"]
              and button_1["text"] != ""):
            print(button_1["text"], "wins!")
            game_over = True

        elif (button_1["text"] == button_5["text"] == button_9["text"]
              and button_1["text"] != ""):
            print(button_1["text"], "wins!")
            game_over = True

        elif (button_2["text"] == button_5["text"] == button_8["text"]
              and button_2["text"] != ""):
            print(button_2["text"], "wins!")
            game_over = True

        elif (button_3["text"] == button_6["text"] == button_9["text"]
              and button_3["text"] != ""):
            print(button_3["text"], "wins!")
            game_over = True

        elif (button_4["text"] == button_5["text"] == button_6["text"]
              and button_4["text"] != ""):
            print(button_4["text"], "wins!")
            game_over = True

        elif (button_7["text"] == button_8["text"] == button_9["text"]
              and button_7["text"] != ""):
            print(button_7["text"], "wins!")
            game_over = True

        elif (button_3["text"] == button_5["text"] == button_7["text"]
              and button_3["text"] != ""):
            print(button_3["text"], "wins!")
            game_over = True

        elif all(btn["text"] != "" for btn in [
           button_1, button_2, button_3,
           button_4, button_5, button_6,
           button_7, button_8, button_9
        ]):
           print("Draw!")
           game_over = True

    def add_x(button):
        nonlocal turn
        nonlocal game_over

        if game_over:
            return

        if button["text"] != "":
            return

        if turn == "X":
            button.config(text="X")
            check_win()
            turn = "O"
        else:
            button.config(text="O")
            check_win()
            turn = "X"

    def restart_game():
       nonlocal turn
       nonlocal game_over

       turn = "X"
       game_over = False

       button_1.config(text="")
       button_2.config(text="")
       button_3.config(text="")
       button_4.config(text="")
       button_5.config(text="")
       button_6.config(text="")
       button_7.config(text="")
       button_8.config(text="")
       button_9.config(text="")

    button_1 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_1))
    button_1.grid(row=0, column=0)

    button_2 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_2))
    button_2.grid(row=0, column=1)

    button_3 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_3))
    button_3.grid(row=0, column=2)

    button_4 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_4))
    button_4.grid(row=1, column=0)

    button_5 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_5))
    button_5.grid(row=1, column=1)

    button_6 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_6))
    button_6.grid(row=1, column=2)

    button_7 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_7))
    button_7.grid(row=2, column=0)

    button_8 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_8))
    button_8.grid(row=2, column=1)

    button_9 = tk.Button(root, text="", width=8, height=4,
                         command=lambda: add_x(button_9))
    button_9.grid(row=2, column=2)

    restart_btn = tk.Button(root,
                            text="Restart",
                            width=10,
                            height=2,
                            command=restart_game
                            )
    restart_btn.grid(row=3, column=0,columnspan=3,padx=10,pady=10)
    root.mainloop()

def quiz_game():
    root = tk.Tk()
    root.title("Quiz Game")
    root.geometry("500x500")

    questions = [
        {
            "question": "Capital of USA?",
            "answers": ["New York", "Stockholm", "Washington DC", "Berlin"],
            "correct": "Washington DC"
        },
        {
            "question": "Capital of France?",
            "answers": ["Los Angeles", "Paris", "Madrid", "Tokyo"],
            "correct": "Paris"
        },
        {
            "question": "Capital of Sweden?",
            "answers": ["Stockholm", "Brazil", "Barcelona", "London"],
            "correct": "Stockholm"
        }
    ]

    current_question = 0
    score = 0

    # --- label ---
    question_label = tk.Label(
        root,
        text=questions[current_question]["question"],
        font=("Arial", 14)
    )
    question_label.pack(pady=20)

    # --- update function ---
    def update_question():
        question_label.config(text=questions[current_question]["question"])

        button_answer1.config(text=questions[current_question]["answers"][0])
        button_answer2.config(text=questions[current_question]["answers"][1])
        button_answer3.config(text=questions[current_question]["answers"][2])
        button_answer4.config(text=questions[current_question]["answers"][3])

    # --- check answer ---
    def check_answer(selected_answer):
        nonlocal current_question, score

        if selected_answer == questions[current_question]["correct"]:
            score += 1

        current_question += 1

        if current_question < len(questions):
            update_question()
        else:
            question_label.config(text=f"Game Over! Score: {score}")

            button_answer1.pack_forget()
            button_answer2.pack_forget()
            button_answer3.pack_forget()
            button_answer4.pack_forget()

    button_answer1 = tk.Button(
        root,
        text=questions[current_question]["answers"][0],
        command=lambda: check_answer(questions[current_question]["answers"][0])
    )
    button_answer1.pack(pady=5)

    button_answer2 = tk.Button(
        root,
        text=questions[current_question]["answers"][1],
        command=lambda: check_answer(questions[current_question]["answers"][1])
    )
    button_answer2.pack(pady=5)

    button_answer3 = tk.Button(
        root,
        text=questions[current_question]["answers"][2],
        command=lambda: check_answer(questions[current_question]["answers"][2])
    )
    button_answer3.pack(pady=5)

    button_answer4 = tk.Button(
        root,
        text=questions[current_question]["answers"][3],
        command=lambda: check_answer(questions[current_question]["answers"][3])
    )
    button_answer4.pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    quiz_game()


