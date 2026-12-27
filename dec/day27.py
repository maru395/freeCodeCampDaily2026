winners = {
    "Rock" : "Scissors",
    "Paper" : "Rock",
    "Scissors" : "Paper"
}

def rock_paper_scissors(player1, player2):
    if player1 == player2:
        return "Tie"
    elif winners[player1] == player2:
        return "Player 1 wins"
    return "Player 2 wins"
