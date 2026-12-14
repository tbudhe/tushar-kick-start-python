import numpy as np
logits = np.array([2.0, 1.0, 0.1])
exps = np.exp(logits)
print("exp:", np.round(exps, 3))
# exp(2.0) = 2.718 × 2.718         = 7.389
# exp(1.0) = 2.718                 = 2.718
# exp(0.1) = 2.718 to the power 0.1 = 1.105
total = exps.sum()
probs = exps / total
print("probs:", np.round(probs, 3))
print("sum:", round(probs.sum(), 3))
print("winner:", np.argmax(probs))
# exp → divide by the sum → argmax picks the winner.