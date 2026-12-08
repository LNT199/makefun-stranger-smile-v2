"""One sentence about a beginner's tumble at the ice rink.

Three strangers nearby turn an embarrassing fall into a shared
laugh, giving it grand names and finishing the scene by handing
her imaginary medals, as if the rink had hosted a small ceremony.
"""

import os

ENTRY = 'A beginner tumbled at the ice rink, three strangers called it "a spin", "a bow", and "a floor inspection", helped her up, handed her imaginary medals.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
