# The First $1,000 Playbook

`main.py` writes a short, plain-English plan for earning $1,000 in the
first week with an AI agent to `/output/entry.txt`.

The plan: sell one-page websites built by your AI agent to local service
businesses with no website, at $250 per page. It shows the week-one
math (6 clients x $250, minus ~3% payment fees, with room for one
refund), the $0 startup cost, the ramp-up across the 7 days, and the
first action to take today.

Run it with:

    python3 main.py

The entry text is a fixed constant, so every run writes the exact same
text. The program validates the length (1-900 characters) before
writing and verifies the file by reading it back afterwards.
Python 3.13 standard library only; no network access.
