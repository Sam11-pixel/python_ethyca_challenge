

#  Ethyca Technical Challenge – Tic-Tac-Toe REST API

## Overview

This project implements a simple Tic-Tac-Toe (Noughts & Crosses) REST API built with FastAPI (Python).
It allows a user to:

* Create a new game
* Make moves against a computer opponent (randomized moves)
* View all moves in chronological order
* List all previously played games

The computer plays automatically after every user move.
Winner detection and draw logic are built-in.

---

##  Tech Stack

* Language: Python 3.10+
* Framework: FastAPI
* Server: Uvicorn
* Data Storage: In-memory dictionary (simple key-value store)

---

##  How to Run

###  Clone the repository

```bash
git clone https://github.com/ethyca/python-takehome-2.git
cd python-takehome-2
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
```

Activate it:

* **Windows (PowerShell):**

  ```bash
  venv\Scripts\activate
  ```


### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the API server

```bash
uvicorn app.main:app --reload
```

### 5️⃣ Open the API docs

Go to: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

You’ll see FastAPI’s interactive Swagger UI — from here you can test every endpoint.

---

## 🧠 API Endpoints

| Method | Endpoint                 | Description                                        |
| ------ | ------------------------ | -------------------------------------------------- |
| `POST` | `/games`                 | Create a new game                                  |
| `POST` | `/games/{game_id}/move`  | Make a move in a specific game (player + computer) |
| `GET`  | `/games/{game_id}/moves` | View all moves for a game                          |
| `GET`  | `/games`                 | List all games played                              |
| `GET`  | `/`                      | Welcome message (helper endpoint)                  |

---

## 🕹 Example Usage

###  Create a new game

**Request:**

```
POST /games
```

**Response:**

```json
{
  "message": "New game created",
  "game": {
    "id": 1,
    "board": [[".",".","."],[".",".","."],[".",".","."]],
    "moves": [],
    "winner": null
  }
}
```

---

###  Make a move

**Request:**

```
POST /games/1/move
```

**Body:**

```json
{ "x": 1, "y": 1 }
```

**Response:**

```json
{
  "board": [
    [".",".","O"],
    [".","X","."],
    [".",".","."]
  ],
  "winner": null
}
```

---

###  Get all moves

```
GET /games/1/moves
```

**Response:**

```json
{
  "game_id": 1,
  "moves": [
    {"player": "X", "x": 1, "y": 1},
    {"player": "O", "x": 2, "y": 0}
  ]
}
```

---

###  List all games

```
GET /games
```

**Response:**

```json
[
  {
    "id": 1,
    "winner": "O",
    "board": [
      ["X",".","O"],
      ["X","X","O"],
      [".",".","O"]
    ],
    "created_at": "2025-10-14T17:53:52.260269"
  }
]
```

---

##  Assumptions

* Board indices start from `(0, 0)` (top-left corner).
* The computer always plays immediately after the user, choosing a random empty cell.
* Simple in-memory storage — data resets when the server restarts.
* No authentication or persistence (not required by challenge).

---

##  Trade-offs

* **Persistence:** Chose in-memory storage over a database for simplicity and speed of setup.
* **Computer logic:** Randomized instead of AI (keeps logic minimal and testable).
* **Concurrency:** In-memory store isn’t thread-safe for real production — fine for demo use.

---

##  Unique Features

* Auto-generated **Swagger documentation** via FastAPI.
* Real-time **winner detection** (horizontal, vertical, diagonal, and draw).
* Full **move history** recorded with both player and computer coordinates.
* Simple, human-readable JSON board structure.
* Easy to extend — can add persistence (SQLite) or smarter AI with minimal changes.

---

##  Time Spent

Approx. 3 hours  total:

* 1 hour – base architecture & endpoints
* 1.5 hours – gameplay logic + testing
* 0.5 hour – polish, validation, documentation

---

##  Possible Next Steps

* Add **SQLite or PostgreSQL** for persistence.
* Add **minimax AI** for optimal computer play.
* Introduce **user profiles** and score tracking.
* Deploy on Render or Vercel for live demo.

---

##  Feedback

This challenge was straightforward but well-designed — it tested API design, code organization, and problem-solving in a contained scope.
I liked that it allowed freedom to be creative while still emphasizing clarity, maintainability, and documentation.
Thanks for a fun exercise!

## Use of AI Support

AI (ChatGPT) was used to speed up boilerplate generation, documentation, and testing examples.  
All logic (move validation, winner detection, and data structures) was manually written, reviewed, and tested.  
AI support helped focus on clarity, correctness, and clean API design within the given time frame.

