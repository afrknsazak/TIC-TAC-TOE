-Python & Minimax

A Tic-Tac-Toe game with python

## FEATURES

* Single-player or Two player mode
* 5 different bot difficulty levels
    * Easy (`easy_bot`): Random moves from empty squares
    * Normal (`normal_bot`): Limits the minimax search to a depth of `max_depth = 3` 
    * Hard (`hard_bot`): Limits the minimax search to a depth of `max_depth = 5`
    * Learned(Very Hard)(`learned bot`): A bot trained using easy, normal, and hard-level bots.
    * Impossible (`impossible_bot`): Limits the minimax search to a depth of `max_depth = 10`

* Score trackging and Replay: 
* Test and Verification Scripts: İt contains auxiliary test files that simülate the bot's win/loss ratios and scan all possible move trees.

## PROJECT STRUCTURE

*  `main.py`: game loop, user input validation(`1-2`format), win/draw controls, score tracking and bot functions based minimax.
* `learning_bot.py`: functions required to train a learning bot.
* `state_keys.json`: memory of learning bot.
*  `test`:
    * `check_bot.py`: Tests whether the specified bot function(`O`) loses or produces an invalid move against all possible sequences of opponent(`X`) moves.
    * `test_bots.py`**: Run simulation games between different bots and print the score distribution.

## INSTALLİTON AND USAGE

It does not requires any extarnal libraries, a standart Python 3 installation is sufficent.

```bash
# start game
python main.py 
```
During the game, enter the moves `row-column` format(between `1-1` and `3-3` e.g.`1-2`)

## Learning Bot (Reinforcement Learning Mode)

A learning bot module that updates its score based on past gaming experiences and stores its strategy in a JSON file.

- **Table and move** During the game, the board state—which cannot be modified—is converted into a key (`tuple`) and every move is scored using the structure (`row, column, symbol`).
- **Reward and update** Based on the outcome at the end of the game (`10-depth`win, `depth-10`lose, `0`draw) the move scores updated using the learning rate (`alpha`).
- **Persistance** The learned state-action score are converted into readable string keys, saved to the `state_keys.json` file and loaded from there during subsequent runs.
- **Training graph** The occurrence of wins, draws, and losses over specific intervals (`windows`) has been visualized using `matplotlib`. 
# Usage
1. **Training and registration:** Generate the `state_keys.json` file by running the training script, or perform fine-tuning on existing data.
2. **Playing the game:** Select the "bot-learning" mode in `main.py` and play against the bot using the saved `state_keys.json` data or test with the helper files in the test folder.

## RUNNİNG TEST

To test the bot all against all possible opponent moves: 

```bash
python python -m test.check_bot
python python -m test.check_bot main impossible_bot
python python -m test.check_bot main hard_bot 20
```

To test the bots against each other 

```bash
python python -m test.test_bots
python python -m test.test_bots main hard_bot normal_bot
python python -m test.test_bots main hard_bot normal_bot 100
```