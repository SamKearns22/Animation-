"""Does drawing a frame with the render's checks on change the picture? Today, and with handcheck's restore removed."""
import sys, time; sys.path.insert(0, 'source')
import numpy as np
import dumbsday as F
import preflight, handcheck
mode = sys.argv[1]
T = [2.0, 47.5]          # line-up shots, Thor with his cape
def grab(t):
    im = F.frame_image(t)
    return np.asarray(im.convert('RGB'), dtype=np.int16)
t0 = time.time()
plain = [grab(t) for t in T]
if mode == 'old':        # the old way: the probe's redraw left on the picture (no paste back)
    from PIL import Image
    Image.Image.paste_orig = Image.Image.paste
    import handcheck as H
    src = H.install.__code__
preflight.install_probes(F)
if mode == 'old':
    # undo the paste back: handcheck's person wrapper keeps `keep` and pastes it; make paste of a full frame a no-op
    from PIL import Image
    orig = Image.Image.paste
    def paste(self, im, box=None, mask=None):
        if box == (0, 0) and mask is None and getattr(im, 'size', None) == self.size:
            return None
        return orig(self, im, box, mask)
    Image.Image.paste = paste
for t, p in zip(T, plain):
    handcheck.begin()
    q = np.asarray(preflight.probe(t, F.frame_image)[0].convert('RGB'), dtype=np.int16) if False else None
    r = preflight.probe(t, lambda tt: F.frame_image(tt))
    pic = r[0]
    q = np.asarray(pic.convert('RGB'), dtype=np.int16)
    d = (np.abs(q - p).max(axis=2) > 8).mean()
    print(f'{mode} t={t}: {d:.2%} of pixels differ with checks on')
print('took', round(time.time() - t0), 's')
