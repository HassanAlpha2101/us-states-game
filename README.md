# U.S. States Game

An interactive geography game built with Python's `turtle` module and `pandas` where players guess U.S. states and see their names plotted onto a blank map[cite: 1, 2].

## Features

- **Interactive Map Display:** Loads a blank U.S. map (`blank_states_img.gif`) and writes guessed state names at their matching `(x, y)` coordinates using `50_states.csv`[cite: 1, 2].
- **Live Score Counter:** Displays current progress in the prompt window title (e.g., `[1/50] of the states correct`).
- **Case-Insensitive Input:** Formats player input with `.title()` so entries like `texas` or `TEXAS` are recognized as `Texas`[cite: 1].
- **Exit & Study Export:** Typing `Exit` ends the game loop early and saves unguessed states to `states_to_learn.csv`[cite: 1].

## Project Structure

```text
├── main.py              # Main game loop, turtle rendering, and CSV export logic
├── 50_states.csv        # Dataset containing state names and their x/y map coordinates
├── blank_states_img.gif # Blank map of the United States used as the game board
└── states_to_learn.csv  # Generated output file listing states to review
```

## Prerequisites & Installation

- **Python 3.x** (with `tkinter` / `turtle` support available in your Python environment)
- **pandas**

Install `pandas` via pip:

```bash
pip install pandas
```

## How to Play

1. Clone or download the repository and open a terminal in the project directory.
2. Run the game:

```bash
python main.py
```

3. Enter a U.S. state name in the pop-up dialog box[cite: 1].
4. If your guess matches a state in `50_states.csv`, it will appear on the map and your score counter will increment[cite: 1].
5. Type `Exit` (or `exit`) whenever you want to stop playing and save your remaining unguessed states to `states_to_learn.csv`[cite: 1].

## Notes & Known Quirks

- `states_to_learn.csv` is written on each iteration of the loop and can accumulate repeated entries across turns if `missing_states` is not reset per round[cite: 1].
- The loop runs while `the_game < 50`, stopping before reaching 50 if all states are guessed[cite: 1].
