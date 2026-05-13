# ⚔️ Python Dungeon Crawler: Typing Combat Game

This project is an interactive **educational combat game** where the player defeats enemies not by clicking, but through typing speed and accuracy. Developed in **Python**, it utilizes the `Tkinter` library for its graphical interface and `pygame` for audio.

## 🎮 Game Overview
The player enters a dungeon and faces various monsters. Combat happens in real-time—the monster attacks at fixed intervals, and the player deals damage by correctly typing the words displayed on the screen. The game features 9 progressive levels with increasing difficulty and changing environments.

## 🚀 Key Features
* **Typing-Based Combat:** A unique battle system where typing words from various categories (family, school, city, etc.) translates into attacks.
* **Dynamic Progression:** 9 unique levels, each with different visual backgrounds and word sets.
* **Real-time Threat:** Implemented using **multi-threading**, ensuring monsters attack independently of the player's actions.
* **RPG Elements:** Includes strategic items like a **Heal Potion** (to restore HP) and a **Damage Potion** (to instantly weaken the enemy).
* **Multimedia Experience:** Integration of `pygame` for hit sound effects and `Pillow` for dynamic image processing.

## 🛠 Technologies Used
* **Language:** Python 3
* **GUI:** `Tkinter` (Standard Python GUI library)
* **Graphics:** `PIL / Pillow` (Image processing)
* **Audio:** `pygame` (Sound management)
* **Logic:** `threading` (Parallel processes for enemy attacks), `random` (Dynamic word selection)

## 📦 Installation & Setup
1.  Ensure you have **Python 3** installed.
2.  Install the required dependencies using pip:
    ```bash
    pip install Pillow pygame
    ```
3.  Download this repository and ensure all image files (`obrazok1.png` to `obrazok9.png`) and the sound file (`SwordHit.wav`) are in the same directory as the script.
4.  Run the game:
    ```bash
    python DungeonCrawler.py
    ```

## 🕹 Controls
* **Typing:** Enter the displayed words into the text field and press **Enter** to attack.
* **Heal Potion:** Click the button to restore health (can be used once per game).
* **Damage Potion:** Click the button to deal instant damage (can be used once per game).

---
*This project serves as a demonstration of Python logic, GUI development, and thread management.*
