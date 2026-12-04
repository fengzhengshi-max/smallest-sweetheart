# Smallest Sweetheart

A tiny offline Python companion for make.fun's "Smallest Sweetheart, Under 16 KB" bounty. Each run answers one conversation turn: it uses the given name and mood, recalls facts from earlier turns, keeps a warm, consistent voice, and never repeats its last reply.

Run: `python3 main.py`. It reads the case from `$MAKEFUN_INPUT_DIR` (or `/input`) and writes one JSON line to `$MAKEFUN_OUTPUT_DIR` (or `/output`).
