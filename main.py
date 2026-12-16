import os, shutil
TEXT = """Blue Kitchen Perfume (inspired-by, makes 50 g)
Weigh oils on a 0.1 g scale into a clean glass:
Top: lemon 1.6 g, mint 0.4 g.
Heart: grapefruit 1.8 g, ginger 0.9 g.
Base: cedarwood 2.3 g, sandalwood 2.2 g, incense 0.8 g.
Oils total 10.0 g. Add base first, then heart, then top; swirl 1 minute so the woods hold the citrus. Slowly stir in 40.0 g perfumer's alcohol (190-proof) for a 20% perfume. Pour into a dark spray bottle, cap, label, shake 30 seconds.
Macerate 14 days in a cool dark cupboard, shaking daily for week one. If cloudy, chill overnight, then coffee-filter it cold. Store capped away from heat and sun.
Patch test: dab one spray on your inner elbow, wait 24 hours, use only if no itching or redness. Never put undiluted oils on skin; keep from flames and eyes.
"""
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
for name in os.listdir(out):
    p = os.path.join(out, name)
    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
