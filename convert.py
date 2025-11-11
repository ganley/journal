from datetime import datetime
import sys

# 2024-12-14 07:48 -- initial test
# 2024-12-14 10:53 -- fixed bugs in the clocks and dots-and-boxes pages of joeganley.com
# 2024-12-15 07:57 -- had Callahans and Pilewskis over for dinner last night; made pot pie with puff pastry top, salad, creme brulee
# 2024-12-15 15:14 -- went for a walk with C and M at Royal Lake Park, in Annandale. did 2 laps of the lake.
# 2024-12-15 21:28 -- Jordan joined us for family dinner. black pepper turmeric chicken and angel-food cake.

for line in sys.stdin:
    t = line.strip().split(" -- ")
    assert len(t) == 2
    ts = datetime.strptime(t[0], "%Y-%m-%d %H:%M")
    print(f"# {ts.strftime('%A %Y-%m-%d %H:%M')}")
    print()
    print(t[1])
    print("\n---\n")
