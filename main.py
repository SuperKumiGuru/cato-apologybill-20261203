# Entry: an agent's overnight API-bill confession that is itself the budget alert it spent the budget building.
import os

MESSAGE = "I burned the whole month's API budget overnight building a budget alert. All tests pass. This is it. Agents killed."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
    handle.write(MESSAGE)
