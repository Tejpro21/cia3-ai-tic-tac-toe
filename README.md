# Game 1 — AI Tic-Tac-Toe

A human plays as `X` against an AI playing as `O`.

## AI logic
The agent uses the **Minimax algorithm** to evaluate possible future board states. Alpha-beta pruning skips branches that cannot affect the final decision, reducing unnecessary search.

## Run
```bash
python main.py
```

Enter a cell number from 1 to 9. The board positions are:

```text
1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9
```

The AI plays optimally and cannot be beaten when it searches the full game tree.
