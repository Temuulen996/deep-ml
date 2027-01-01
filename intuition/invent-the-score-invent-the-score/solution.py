import numpy as np

def similarity(search, doc):
    search = np.asarray(search, dtype=float)
    doc = np.asarray(doc, dtype=float)
    denom = np.linalg.norm(search) * np.linalg.norm(doc)
    if denom == 0:
        return 0.0
    return float(np.dot(search, doc) / denom)