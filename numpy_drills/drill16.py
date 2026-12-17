import numpy as np
import math
a = [10, 20, 30, 50]
lo = min(a)
hi = max(a)
scaled = []
for x in a:
    scaled.append((x-lo)/(hi-lo))
print(f"scaled: {scaled}")

arr = np.array(a)
scaled = ((arr - arr.min()) /(arr.max()-arr.min()))
print(f"scaled np: {scaled}")
print(f"check: {min(scaled)},{max(scaled)}")