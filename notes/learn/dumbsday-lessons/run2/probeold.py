"""The old way: handcheck's probe redraw left on the picture (its paste-back taken out), checks on vs off."""
import sys, time, inspect, textwrap; sys.path.insert(0, 'source')
import numpy as np
import dumbsday as F
import preflight, handcheck as H
src = textwrap.dedent(inspect.getsource(H.install)).replace('img.paste(keep, (0, 0))', 'pass')
assert 'pass' in src
exec(compile(src, H.__file__, 'exec'), vars(H))
T = [2.0, 47.5]
def arr(im): return np.asarray(im.convert('RGB'), dtype=np.int16)
t0 = time.time()
plain = [arr(F.frame_image(t)) for t in T]
preflight.install_probes(F)
for t, p in zip(T, plain):
    q = arr(preflight.probe(t, F.frame_image)[0])
    print(f'old t={t}: {(np.abs(q - p).max(axis=2) > 8).mean():.2%} of pixels differ with checks on')
print('took', round(time.time() - t0), 's')
