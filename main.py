import os

# Three cheap ingredients, one small trick: low heat, cold butter off the heat.
# Bait first, recipe second: the hook promises silk, the method delivers it.
LINE = "Tastes like $24 bistro silk, costs pennies: eggs, butter, chives — whisk low and slow, fold cold butter off heat, shower chives; never scramble."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
