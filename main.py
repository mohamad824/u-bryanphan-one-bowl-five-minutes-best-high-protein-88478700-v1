import os

ENTRY = "150g Greek yogurt + 30g whey, stir 15g honey; top 40g granola, 1 sliced banana, pinch salt. Freeze 2 min for crunch. Creamy-tangy, 38g protein, ready in 5 min."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

# verify length
assert len(ENTRY) <= 180, len(ENTRY)
print("OK", len(ENTRY))
