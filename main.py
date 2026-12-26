import os

# A 2030 prediction that is only slightly ahead of the smart bin
# already judging the recycling: soon it starts returning parcels.
LINE = "By 2030, bins will sort your recycling and send the difficult items back."

# Normalise whitespace so a future edit cannot sneak a double
# space or a line break into the submitted line.
LINE = " ".join(LINE.split())

# The brief caps the prediction at 180 characters; fail loudly
# here rather than ship a line the gate would refuse.
assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) <= 180, len(LINE)
assert LINE.endswith("."), "prediction ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")
