# RPS.py
def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    guess = "R"  # default

    if len(opponent_history) >= 3:
        last_three = opponent_history[-3:]
        if last_three == ["R", "R", "R"]:
            guess = "P"
        elif last_three == ["P", "P", "P"]:
            guess = "S"
        elif last_three == ["S", "S", "S"]:
            guess = "R"
        else:
            # Predict next move based on last move
            guess = {"R": "P", "P": "S", "S": "R"}[opponent_history[-1]]

    return guess
