"""MAP  fastdisc: a disc closing, dot for dot the same as cv2.morphologyEx but many times faster for big discs (Patriot
Christmas chat 6, 23 Dec: seated trousers' knees in a close view took half of every drawing's time).

  close_(mask, disc) .... cv2.morphologyEx(mask, MORPH_CLOSE, disc): grown then shrunk by the disc, counted through a Fourier
                          transform (cv2.filter2D) instead of dot by dot; kittest disc_closing_same
"""


def _grow(m, disc):
    import cv2
    import numpy as np
    return (cv2.filter2D(m.astype(np.float32), cv2.CV_32F, disc.astype(np.float32), borderType=cv2.BORDER_CONSTANT) > .5).astype(np.uint8)


def close_(mask, disc):
    """mask: 0 and 1, uint8; disc: a symmetric structuring element of odd size."""
    import cv2
    if disc.shape[0] < 21:
        return cv2.morphologyEx(mask, cv2.MORPH_CLOSE, disc)
    return 1 - _grow(1 - _grow(mask, disc), disc)
