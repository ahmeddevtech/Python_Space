# Turtle Racing

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white) ![Tkinter / Turtle](https://img.shields.io/badge/UI-Tkinter%20%2F%20Turtle-2E8B57) ![Interactive](https://img.shields.io/badge/Mode-Interactive-orange)

A desktop turtle race made with Python's built-in Turtle graphics. Pick a racer and click the canvas to boost it toward the finish.

---

## Features

- **Choose your racer:** Select a color from the racers in the game.
- **Click to boost:** Left-click the canvas to speed up your turtle.
- **Flexible race size:** Race with 2–10 turtles.
- **Randomized opponents:** Other turtles move a random distance each turn.
- **Console results:** See the winner and your chosen color after the race.

---

## Project Structure

```text
turtle-racing-(Medium)/
├── README.md
├── images/
│   ├── step-1-console-setup.png
│   ├── step-2-turtle-race.png
│   └── step-3-result.png
└── turtle-racing.py
```

---

## Quick Start

### Requirements

- **Python 3** with **Tkinter**

No extra packages are needed.

### Run

Run from this folder:

```bash
python turtle-racing.py
```

Enter 2–10 racers and choose a displayed color in the console. The race window then opens.

> **Note:** Enter setup choices in the console. During the race, left-click the canvas to boost. Closing the Turtle window early may leave no winner.

---

## Run Walkthrough

### Step 1: Choose the racers

Enter the racer count and choose a displayed color in the console.

![Console prompts for racer count and color](./images/step-1-console-setup.png)

### Step 2: Play the race

The Turtle window shows the racers. Left-click to boost your turtle.

![Turtle Racing window with colored racers](./images/step-2-turtle-race.png)

### Step 3: See the result

When a turtle finishes, the console prints the winner and your chosen color.

![Console output showing the winner and selected color](./images/step-3-result.png)

---

## Controls & Balance

| Control or setting | What it means |
|:--|:--|
| **Left-click** | Adds 3 boost points (maximum: 16). |
| **Boost fade** | Removes 1 point after each full turn. |
| **Your turtle's speed** | 6 units per turn with 2–4 racers; 4 with 5–10. |
| **Other turtles' speed** | Random 1–11 units with 2–4 racers; 1–15 with 5–10. |
| **Race setup** | Choose 2–10 racers; their colors are selected at random. |

---

## Roadmap / Limitations

- **Console-based setup and results:** The game window has no score or control meters.
- **One race per launch:** There is no replay or saved result history.
- **Possible improvement:** Add replay and a results history.

---