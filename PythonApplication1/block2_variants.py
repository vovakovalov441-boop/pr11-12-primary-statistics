import numpy as np

TITLE = "Server RAM usage, MB"


def sample(n=200):
    np.random.seed(42)
    return np.random.normal(1024, 128, n)


def interval_series(x, k=8):
    h = (x.max() - x.min()) / k
    edges = x.min() + h * np.arange(k + 1)
    counts = np.histogram(x, bins=edges)[0]
    mids = (edges[:-1] + edges[1:]) / 2
    w = counts / len(x)
    return edges, mids, counts, w, w / h, h


def grouped_stats(mids, counts):
    n = counts.sum()
    m = (counts * mids).sum() / n
    s2 = (counts * (mids - m) ** 2).sum() / (n - 1)
    return m, s2