from datetime import datetime
from calculator import start_calculator
from weather import weather
from My_projects import number_game,play_game,square_game,xo_game,quiz_game
from notes import notes
import webbrowser
def assistant_app():
    print(  "╔══════════════╗"
          "\n║ 🤖Y_assistant║"
          "\n╚══════════════╝")
    print("I am your assistant")
    print("\nHere you can check the time, "
          "the weather, use a calculator, "
          "play games, write in notes, "
          "and watch YouTube.")
    while True:
        question = input("What do you want? ")
        if "time" in question.lower():
            now = datetime.now()
            print(f"🕒 Time: {now.strftime('%H:%M:%S')}")
            print(f"📅 Date: {now.strftime('%d.%m.%Y')}")
            print(f"📆 Day: {now.strftime('%A')}")
        elif "weather" in question.lower():
            print("Searching...📡")
            weather()
        elif "calculator" in question.lower():
            start_calculator()
        elif question.lower() == "exit":
            break
        elif "watch" in question.lower() or "youtube" in question.lower():
            while True:
                youtube = input("Which YouTube channel do you want to watch? "
                                "(type 'exit' to return) ")
                if youtube.lower() == "exit":
                    break
                webbrowser.open_new_tab(
                    "https://www.youtube.com/results?search_query=" + youtube
                )
        elif "game" in question.lower():
            game = input("What game do you want to play(guess number(gn), "
                         "\nrock,paper,scissors(rps), "
                         "\nsquare game(sg), "
                         "\nxo_game(xo) "
                         "\nor quiz_game(qg) ? ")
            if game.lower() == "gn":
                number_game()
            elif game.lower() == "rps":
                play_game()
            elif game.lower() == "sg":
                square_game()
            elif game.lower() == "xo":
                xo_game()
            elif game.lower() == "qg":
                quiz_game()
            else:
                print("invalid option")
        elif "notes" in question.lower():
            notes()
        else:
            print("I don't understand❓⚠️")
            print("Error\n")

assistant_app()