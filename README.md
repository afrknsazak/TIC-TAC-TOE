-Python & Minimax

A Tic-Tac-Toe game with python

## FEATURES
* Single-player or Two player mode
* 4 different bot difficulty levels
    * Easy (`easy_bot`): Random moves from empty squares
    * Normal (`normal_bot`): Limits the minimax search to a depth of `max_depth = 3` 
    * Hard (`hard_bot`): Limits the minimax search to a depth of `max_depth = 5`
    * Impossible (`impossible_bot`): Limits the minimax search to a depth of `max_depth = 10`
* Score trackging and Replay: 
* Test and Verification Scripts: İt contains auxiliary test files that simülate the bot's win/loss ratios and scan all possible move trees

## PROJECT STRUCTURE
*  `main.py`: game loop, user input validation(`1-2`format), win/draw controls, score tracking and bot functions based minimax
*  `test`:
    * `check_bot.py`: Tests whether the specified bot function(`O`) loses or produces an invalid move against all possible sequences of opponent(`X`) moves
    * `test_bots.py`: Run simulation games between different bots and print the score distribution

## INSTALLİTON AND USAGE

It does not requires any extarnal libraries, a standart Python 3 installation is sufficent.

```bash
# start game
python main.py
```
During the game, enter the moves `row-column` format(between `1-1` and `3-3` e.g.`1-2`)

# RUNNİNG TEST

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