import sys, time; sys.path.insert(0, 'source')
import dumbsday as F, hookcheck
F.HOOK = ('Avengers Demand Better Looking Movie \U0001F3A5', {'until': 3.9})
print('with KEEP_CLEAR = [] :', hookcheck.faults(F) or 'clear of everything listed')
del F.KEEP_CLEAR
t = time.time()
print('without it           :', hookcheck.faults(F)); print('took', round(time.time()-t), 's')
