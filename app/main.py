from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .storage import GameStorage
from .game_logic import make_move, computer_move, check_winner

app = FastAPI(title="Tic-Tac-Toe API", version="1.0")

storage = GameStorage()

class Move(BaseModel):
    x: int
    y: int

@app.post("/games", summary="Create a new game")
def create_game():
    game = storage.create_game()
    return {"message": "New game created", "game": game}

@app.post("/games/{game_id}/move", summary="Make a move in the game")
def make_player_move(game_id: int, move: Move):
    game = storage.get_game(game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")

    if game["winner"]:
        return {"message": f"Game already finished with winner: {game['winner']}"}

    try:
        make_move(game["board"], move.x, move.y, "X")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    storage.record_move(game_id, {"player": "X", "x": move.x, "y": move.y})

    # Check if player won
    winner = check_winner(game["board"])
    if winner:
        game["winner"] = winner
        return {"board": game["board"], "winner": winner}

    # Computer makes a move and record the coordinates
    from .game_logic import get_available_moves
    available = get_available_moves(game["board"])
    if available:
        import random
        x, y = random.choice(available)
        make_move(game["board"], x, y, "O")
        storage.record_move(game_id, {"player": "O", "x": x, "y": y})

    winner = check_winner(game["board"])
    if winner:
        game["winner"] = winner

    return {"board": game["board"], "winner": winner or None}


@app.get("/games", summary="List all games")
def list_games():
    return storage.list_games()

@app.get("/games/{game_id}/moves", summary="List moves for a specific game")
def list_game_moves(game_id: int):
    game = storage.get_game(game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return {"game_id": game_id, "moves": game["moves"]}
