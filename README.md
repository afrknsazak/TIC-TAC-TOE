# Python & Minimax Tic-Tac-Toe

A Tic-Tac-Toe game in Python featuring Minimax bots of varying difficulty and a reinforcement learning bot.

## FEATURES

- Single-player or two-player mode
- 5 bot difficulty levels:
  - **Easy (`easy_bot`):** Random moves from empty squares
  - **Normal (`normal_bot`):** Limits Minimax search to `max_depth = 3`
  - **Hard (`hard_bot`):** Limits Minimax search to `max_depth = 5`
  - **Learned (`test_bot`):** A bot trained against `easy_bot`, `normal_bot`, and `hard_bot`
  - **Impossible (`impossible_bot`):** Limits Minimax search to `max_depth = 10`
- Score tracking and replay
- Test and verification scripts that simulate win/draw/loss ratios and scan game move trees

## PROJECT STRUCTURE

- `main.py`: Game loop, user input validation (`1-2` format), win/draw checks, score tracking, and Minimax bot implementations.
- `learning_bot.py`: Training, evaluation, serialization, and plotting logic for the learning bot.
- `state_keys.json`: Saved state-action values for the learning bot.
- `test/`:
  - `check_bot.py`: Tests whether the specified bot (`O`) loses or makes an invalid move across opponent (`X`) move sequences.
  - `test_bots.py`: Runs simulation games between bots and prints the score distribution.

## INSTALLATION AND USAGE

Core gameplay uses only the Python 3 standard library. To plot learning curves in `learning_bot.py`, install `matplotlib`:

```bash
pip install matplotlib
```

## Usage
**Train and save (state_keys.json):**

```Bash
python learning_bot.py --train_mode --bots easy normal hard --epsilon 20 --episodes 5000 --window 200 --filename state_keys.json --alpha 0.1
```

**Evaluate saved bot:**
```Bash
python learning_bot.py --bots normal --episodes 1000 --window 100 --filename state_keys.json
```

**Play against the learned bot:**
```Bash
python main.py
```

## RUNNING TESTS
Scan opponent move sequences:

```Bash
python -m test.check_bot
python -m test.check_bot main impossible_bot
python -m test.check_bot main hard_bot 20
```

**Simulate matches between bots:**

```Bash
python -m test.test_bots
python -m test.test_bots main hard_bot normal_bot
python -m test.test_bots main hard_bot normal_bot 100
```

