import random
import time


def select_first_player(mode):
    while True:
        first_player = ""
        if not mode:
            first_player = input("Select first player(X OR O):").strip().upper()
        else:
            player = input("Select your turn first or second(f-first,s-second)):").strip().lower()
            if player == "f" or player == "first":
                first_player = "X"
            elif player == "s" or player == "second":
                first_player = "O"
        if first_player == "X":
            second_player = "O"
            return first_player, second_player
        elif first_player == "O":
            second_player = "X"
            return first_player, second_player
        else:
            print("Please select a valid player")


def select_mode():
    while True:
        mode = input("1-two player mode\n2-single player mode:\n").strip()
        if mode == "1":
            return False
        elif mode == "2":
            while True:
                difficulty = input("Select a difficulty level\n1-Easy Mod\n2-Normal Mod\n3-Hard Mod:\n4-Impossible Mod\n5-Learned Mod\n").strip()
                if difficulty == "1":
                    return "easy_bot"
                elif difficulty == "2":
                    return "normal_bot"
                elif difficulty == "3":
                    return "hard_bot"
                elif difficulty == "4":
                    return "impossible_bot"
                elif difficulty == "5":
                    return "learned_bot"
                else:
                    print("Please select a level")

        else:
            print("Please select a mode(1-2)")


def select_symbol():
    while True:
        player_symbol = input("Select your symbol(X-O):\n").strip().upper()
        if player_symbol == "X":
            return "O", "X"
        elif player_symbol == "O":
            return "X", "O"
        else:
            print("Please select a valid symbol")


def again_check():
    while True:
        again_check = input("Do you want play again(Yes or No): ").lower()
        if again_check == "yes" or again_check == "y":
            return True

        elif again_check == "no" or again_check == "n":
            return False

        else:
            print("Please enter yes(y) or no(n)")


def get_move(mark):
    try:
        input_mark = mark.strip()
        if len(input_mark) != 3 or input_mark[1] != "-":
            return False

        row = int(input_mark[0])
        column = int(input_mark[2])

        if row not in (1, 2, 3) or column not in (1, 2, 3):
            return False
        return row-1, column-1
    except ValueError:
        return False


def move(table, player, input_mark=()):
    while True:
        if input_mark == ():
            input_mark = input(f"Enter the row and column for the area you wish to mark(e.g. 1-2){player}: ")
            get_move_check = get_move(input_mark)
        else:
            get_move_check = input_mark

        if get_move_check:
            row, column = get_move_check
            if table[row][column] == " ":
                table[row][column] = player
                break
            else:
                print("This area is already marked")

        else:
            print("Please enter a valid area")
        input_mark = ()


def print_table(table):
    dividing_line = "─" * 3 + "┼" + "─" * 3 + "┼" + "─" * 3
    for i, line in enumerate(table):
        print(f" {line[0]} │ {line[1]} │ {line[2]} ")
        if i < len(table) - 1:
            print(dividing_line)
    print("\n")


def check_winner(table, player):
    winning_combinations = (((0, 0), (0, 1), (0, 2)), ((1, 0), (1, 1), (1, 2)), ((2, 0), (2, 1), (2, 2)),
                            ((0, 0), (1, 0), (2, 0)), ((0, 1), (1, 1), (2, 1)), ((0, 2), (1, 2), (2, 2)),
                            ((0, 0), (1, 1), (2, 2)), ((0, 2), (1, 1), (2, 0)))

    for win in winning_combinations:
        if all(table[row][column] == player for row, column in win):
            return True
    return False


def check_draw(table):
    return all(cell != " " for row in table for cell in row)


def print_score(scores):
    print(f"Player_X: {scores['X']}")
    print(f"Player_O: {scores['O']}")
    print(f"Draw: {scores['draw']}\n")


def minimax(table, is_maximizing, depth, bot_symbol, player_symbol, max_depth):
    if check_winner(table, bot_symbol):
        return 10-depth

    if check_winner(table, player_symbol):
        return depth-10

    if check_draw(table):
        return 0
    if depth == max_depth:
        return 0
    if is_maximizing:
        best_score = float("-inf")

        for row in range(3):
            for column in range(3):
                if table[row][column] == " ":
                    table[row][column] = bot_symbol
                    score = minimax(table, False, depth+1, bot_symbol, player_symbol, max_depth)
                    table[row][column] = " "
                    if score > best_score:
                        best_score = score

        return best_score
    else:
        best_score = float("inf")

        for row in range(3):
            for column in range(3):
                if table[row][column] == " ":
                    table[row][column] = player_symbol
                    score = minimax(table, True, depth+1, bot_symbol, player_symbol, max_depth)
                    table[row][column] = " "
                    if score < best_score:
                        best_score = score

        return best_score


def choose_best_move(table, bot_symbol, player_symbol, max_depth):
    best_score = float("-inf")
    best_moves = []

    for row in range(3):
        for column in range(3):
            if table[row][column] == " ":
                table[row][column] = bot_symbol
                score = minimax(table, False, 1, bot_symbol, player_symbol, max_depth)
                table[row][column] = " "
                if score > best_score:
                    best_score = score
                    best_moves = [(row, column)]
                elif score == best_score:
                    best_moves.append((row, column))

    return random.choice(best_moves)


def easy_bot(table, bot_symbol, player_symbol):
    empty_areas = [(row, column) for row in range(3) for column in range(3) if table[row][column] == " "]
    return random.choice(empty_areas)


def normal_bot(table, bot_symbol, player_symbol):
    return choose_best_move(table, bot_symbol, player_symbol, 3)


def hard_bot(table, bot_symbol, player_symbol):
    return choose_best_move(table, bot_symbol, player_symbol, 5)


def impossible_bot(table, bot_symbol, player_symbol):
    return choose_best_move(table, bot_symbol, player_symbol, 10)


def learned_bot(table, bot_symbol, player_symbol):
    from learning_bot import load_state_keys, table_to_tuple

    state_keys = load_state_keys()

    empty_areas = [(row, column) for row in range(3) for column in range(3) if table[row][column] == " "]
    state_key = table_to_tuple(table)
    best_moves = []

    if state_key in state_keys:
        best_point = float("-inf")

        for (r, c, sym), point in state_keys[state_key].items():

            if sym == bot_symbol and (r, c) in empty_areas:
                if point > best_point:
                    best_moves = [(r, c)]
                    best_point = point
                elif point == best_point:
                    best_moves.append((r, c))

        if best_moves:
            return random.choice(best_moves)

    return random.choice(empty_areas)


def play_game(scores, mode, bot_symbol=None, player_symbol=None):
    table = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
    first_player, second_player = select_first_player(mode)
    counter = 1
    print_table(table)
    botes = {"easy_bot": easy_bot, "normal_bot": normal_bot, "hard_bot": hard_bot, "impossible_bot": impossible_bot, "learned_bot": learned_bot}
    while True:
        if counter % 2 == 1:
            player = first_player
        else:
            player = second_player
        if not mode:
            move(table, player)
            print_table(table)
        else:
            bot_mod = botes[mode]
            if player == bot_symbol:
                move(table, player, bot_mod(table, bot_symbol, player_symbol))
                print("Bote is moving\n")
                time.sleep(0.3)
                print_table(table)
            else:
                move(table, player)
                print_table(table)

        if check_winner(table, player):
            print(f"{player} wins\n")
            scores[player] += 1
            print_score(scores)
            break

        else:
            if check_draw(table):
                print("Game is over; it is a draw")
                scores["draw"] += 1
                print_score(scores)
                break
        counter += 1


def main():
    scores = {"X": 0, "O": 0, "draw": 0}
    again = True
    mode = select_mode()
    if mode:
        bot_symbol, player_symbol = select_symbol()
    while again:
        if mode:
            play_game(scores, mode, bot_symbol, player_symbol)
        else:
            play_game(scores, mode)
        if not again_check():
            again = False


if __name__ == "__main__":
    main()
