from main import move, check_winner, check_draw
import importlib
import sys


def test_play(scores, counter, first_bot, second_bot):

    table = [[" "]*3 for i in range(3)]
    while True:

        if counter % 2 == 0:
            player = "X"
            move(table, "X", first_bot(table, "X", "O"))
        else:
            player = "O"
            move(table, "O", second_bot(table, "O", "X"))

        if check_winner(table, player):
            scores[player] += 1
            break

        else:
            if check_draw(table):
                scores["draw"] += 1
                break
        counter += 1


def main():
    module_name = sys.argv[1] if len(sys.argv) > 1 else "main"
    first_function_name = sys.argv[2] if len(sys.argv) > 2 else "normal_bot"
    second_function_name = sys.argv[3] if len(sys.argv) > 3 else "hard_bot"
    number_of_games = int(sys.argv[4]) if len(sys.argv) > 4 else 100
    first_bot = getattr(importlib.import_module(module_name), first_function_name)
    second_bot = getattr(importlib.import_module(module_name), second_function_name)
    scores = {"X": 0, "O": 0, "draw": 0}
    print(f"{first_function_name}: X, {second_function_name}: O")
    print(f"first player: {first_function_name}, second player: {second_function_name}")
    half = number_of_games//2
    for i in range(number_of_games+1):
        if i < half:
            test_play(scores, 0, first_bot, second_bot)
        elif i == half:
            print(scores)
            print(f"first player: {second_function_name}, second player: {second_function_name}")
        else:
            test_play(scores, 1, first_bot, second_bot)
    print(scores)


if __name__ == "__main__":
    main()
