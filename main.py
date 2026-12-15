import os
TEXT = """SAME-FACE LOCK: paste FACE+STYLE+LIGHT verbatim; change only [slots].
FACE: "Mara Vale, 29, East Asian, oval face, soft square jaw; almond eyes one eye-width apart, dark-brown irises, straight low brows, mole under left eye; straight nose, full lower lip, visible pores; center-parted black hair past shoulders."
STYLE+LIGHT: "35mm film still, low-saturation slate/camel palette, soft contrast; key light large window camera-left 4300K, faint warm rim behind-right; shallow depth of field, fine grain."
TEMPLATE: [FACE]+[STYLE+LIGHT]+"Scene:[scene]. Pose:[pose]. Wardrobe:[wardrobe]. Camera:[shot], eye-level."
SCENES: 1) dusk platform, camel coat, cream scarf, into lens. 2) ferry cabin, beige trench, plaid scarf, gaze past camera. 3) snowy ridge blue hour, grey beanie, three-quarter face, amber valley lights.
CHECK (fail=redo): mole present; eye spacing/brows same; center parting; key left 4300K; palette slate/camel; pores, no plastic skin; hands ok; age 29."""
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(TEXT)
print(len(TEXT))
