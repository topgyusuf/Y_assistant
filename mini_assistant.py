from datetime import datetime
from calculator import start_calculator
from weather import get_weather
import webbrowser
def assistant_app():
    print(  "╔══════════════╗"
          "\n║ 🤖Y_assistant║"
          "\n╚══════════════╝")
    print("I am your assistant")
    print("\nHere you can check the time, "
          "the weather, use a calculator,"
          "and watch youtube")
    while True:
        question = input("What do you want? ")
        if "time" in question.lower():
            now = datetime.now()
            print(f"🕒 Time: {now.strftime('%H:%M:%S')}")
            print(f"📅 Date: {now.strftime('%d.%m.%Y')}")
            print(f"📆 Day: {now.strftime('%A')}")
        elif "weather" in question.lower():
            print("📡 Searching...")
            get_weather()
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
        else:
            print("I don't understand❓⚠️")
            print("Error\n"*5)

assistant_app()