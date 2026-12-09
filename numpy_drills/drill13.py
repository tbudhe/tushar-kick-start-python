import numpy as np
scores = np.array([0.2, 0.9, 0.5, 0.7])
order = np.argsort(scores)
print("argsort:", order)
desc = order[::-1]
print("descending:", desc)
top = desc[:2]
print("top 2 indices:", top)
top_scores = scores[top]
print("top 2 scores:", top_scores)