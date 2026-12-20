import sys, time; sys.path.insert(0, 'source')
import dumbsday as F, cutmatch
t = time.time()
r = cutmatch.faults(F, '/tmp/claude-0/s/797023622335/scratchpad/cut', only={'cut L->samw'})
print('FAULTS', r); print('took', round(time.time() - t), 's')
