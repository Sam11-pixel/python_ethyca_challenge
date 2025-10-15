from datetime import datetime
from .game_logic import create_empty_board

class GameStorage:
    def __init__(self):
        self.games = {}
        self.counter = 1

    def create_game(self):
        game_id = self.counter
        self.counter += 1
        self.games[game_id] = {
            "id": game_id,
            "board": create_empty_board(),
            "moves": [],
            "winner": None,
            "created_at": datetime.utcnow().isoformat()
        }
        return self.games[game_id]

    def get_game(self, game_id):
        return self.games.get(game_id)

    def list_games(self):
        return sorted(self.games.values(), key=lambda g: g["id"])

    def record_move(self, game_id, move):
        self.games[game_id]["moves"].append(move)
