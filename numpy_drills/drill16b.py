import numpy as np
bm25 = np.array([12.4, 3.1, 7.8])
cos = np.array([0.83, 0.91, 0.40])
bm25_scaled = ((bm25-bm25.min())/(bm25.max()-bm25.min()))
cos_scaled = ((cos-cos.min())/(cos.max()-cos.min()))
print(f"bm25_scaled: {bm25_scaled}")
print(f"cos_scaled: {cos_scaled}")
blended = (bm25_scaled+cos_scaled)/2
print(f"blended: {blended}")
print(f"winner: {np.argmax(blended)}")