import numpy as np


def oddness(value, readings):
    """Гаж утгад (outlier) тэсвэртэй хувилбар: median ба MAD ашиглана."""
    arr = np.asarray(readings, dtype=np.float64).reshape(-1)
    if arr.size == 0:
        raise ValueError("readings хоосон байж болохгүй.")

    v = float(value)
    if not np.isfinite(v) or not np.all(np.isfinite(arr)):
        raise ValueError("value болон readings нь төгсгөлөг (finite) тоонууд байх ёстой.")

    med = float(np.median(arr))
    mad = float(np.median(np.abs(arr - med)))

    if mad == 0.0:
        return 0.0

    # 0.6745 нь хэвийн тархалттай үед MAD-ийг стандарт хазайлттай жиших тогтмол.
    return float(0.6745 * (v - med) / mad)