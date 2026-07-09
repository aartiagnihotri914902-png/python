import time
import os

# Colors
BLUE = "\033[38;5;27m"
PURPLE = "\033[38;5;93m"
RED = "\033[38;5;196m"
WHITE = "\033[97m"
RESET = "\033[0m"

lyrics = [
    (BLUE, "✨ Walking through the morning light... 🌄", 2),
    (PURPLE, "💙 Dreams are shining warm and bright... 🌙", 2),
    (RED, "❤️ Step by step we move ahead... 🚶", 2),
    (WHITE, "🌟 Hope and courage always spread... ✨", 2),
    (PURPLE, "🎶 Keep on smiling, never fear... 😊", 2),
]

def typing(text, color):
    print(color, end="")
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(0.04)
    print(RESET)

os.system("cls" if os.name == "nt" else "clear")

print("\n🎵 Music Player Started 🎵\n")
time.sleep(1)

for color, line, delay in lyrics:
    typing(line, color)
    time.sleep(delay)

print("\n✅ Song Finished")