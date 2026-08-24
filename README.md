# Dice Roller V1 🎲

Dice Roller V1 is a simple command-line dice rolling program built with Python by Abdul Raffay (Ari).

The player can choose how many sides the dice should have and then roll it as many times as they want.

## ✨ Features

* 🎲 Custom dice sides
* 🔢 Choose the number of dice sides
* 🎯 Random dice rolls
* 🔄 Multiple rolls
* 🛡️ Positive number validation
* ❌ Invalid number handling
* ⌨️ Invalid yes/no input handling
* 🛑 Option to stop rolling
* 📊 Displays the result of every roll

## 🛠️ Built With

* Python
* Random module

## 🚀 How To Run

Clone the repository:

```bash
git clone https://github.com/aridev24/Dice-Roller-V1.git
```

Open the project folder:

```bash
cd Dice-Roller-V1
```

Run the program:

```bash
python diceroller.py
```

## 🎮 How To Use

1. Start the program.
2. Enter how many sides you want your dice to have.
3. Choose whether you want to roll the dice.
4. If you enter `yes`, the dice will generate a random number.
5. Continue rolling as many times as you want.
6. Enter `no` to exit the program.

### 🎲 Example

You can create a normal six-sided dice:

```text
How many sides should the dice have? 6
Roll Dice? yes/no: yes
You Roll: 4
```

Or create a custom 20-sided dice:

```text
How many sides should the dice have? 20
Roll Dice? yes/no: yes
You Roll: 17
```

## 🛡️ Input Validation

The program checks whether the number of dice sides is valid.

For example:

```text
How many sides should the dice have? abc
Please Only Enter a Vaild Positive Number!

How many sides should the dice have? -5
Please Enter a Vaild Positive Number!

How many sides should the dice have? 20
Roll Dice? yes/no: yes
You Roll: 13
```

The program also handles invalid answers when asking whether to roll:

```text
Roll Dice? yes/no: hello
Invalid input. Please enter 'yes' or 'no'.
```

## 📚 What I Learned

While building Dice Roller V1, I practiced and learned:

* 🧩 **Variables** — storing the number of dice sides and roll results
* 🎲 **Random module** — using `random.randint()` to generate random numbers
* ⌨️ **User input** — receiving information from the player
* 🔄 **While loops** — allowing the player to roll multiple times
* 🔀 **If / elif / else** — controlling different program outcomes
* 🔢 **Type conversion** — converting user input into integers using `int()`
* 🛡️ **Try / except** — handling invalid number input
* 🔁 **Continue** — restarting the loop after invalid input
* 🛑 **Break** — stopping the program when the player chooses `no`
* 🧠 **Input validation** — making sure the number of sides is positive
* 🐛 **Debugging** — testing different inputs and fixing problems
* 🎯 **Random number generation** — generating values within a custom range

## 🧠 What This Project Practiced

This project helped me practice concepts from my previous Python projects and combine them into a small but complete program.

I practiced loops, conditions, user input, error handling, input validation, and random number generation.

I also learned about `random.randint()`, which is useful when a random integer needs to be generated between two values.

## 🎯 Future Ideas

Future versions may include:

* 🎲 Rolling multiple dice
* 📊 Displaying roll statistics
* 📈 Showing the most frequently rolled number
* 🎯 Different types of dice
* 🔢 Custom number of dice
* 🏆 High-score or statistics system
* 🖥️ Graphical User Interface (GUI)
* 🎨 Improved UX and UI
* 💾 Saving roll statistics
