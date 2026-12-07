import numpy as np
query = np.array([1, 2, 3])
doc_a = np.array([2, 4, 6])
doc_b = np.array([3, 2, 1])
doc_c = np.array([-1, -2, -3])
dot = np.dot(query,doc_a)
print(f"dot: {dot}")

docs = [doc_a, doc_b, doc_c]     # line 2
for doc in docs:
    len_d = np.linalg.norm(doc)
    dot = sum(q * d for q, d in zip(query, doc))        # Drill 11
    len_q = np.linalg.norm(query)
    len_d = np.linalg.norm(doc)
    cos = dot / (len_q * len_d)                          # 1 same, 0 unrelated, -1 opposite
    print(f"cos: {round(cos, 3)}")