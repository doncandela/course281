"""cg.py 11/19/26
CG method"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.sparse import lil_array
from scipy.sparse.linalg import cg
from time import perf_counter

# Define problem.
ll = 1.0   # square edge, m
vvtop = 50.
vvbot = -100.
vvleft = -100.
vvright = 100.   # voltages on edges, V
nn = 100         # points on each edge

def k(r,c):
    return nn*r+c
# Make L array and RHS vector b #
nnsq = nn*nn
b = np.zeros(nnsq)
l = lil_array((nnsq,nnsq))

for r in range(nn):
    for c in range(nn):
        kc = k(r,c)
        l[kc,kc] = -4
        if c<nn-1:
            l[kc,k(r,c+1)] = 1   # neighbor to right
        else:
            b[kc] -= vvright      # right BC
        if c>0:
            l[kc,k(r,c-1)] = 1   # neighbor to left
        else:
            b[kc] -= vvleft      # left BC
        if r<nn-1:
            l[kc,k(r+1,c)] = 1   # neighbor up
        else:
            b[kc] -= vvtop      # top BC
        if r>0:
            l[kc,k(r-1,c)] = 1   # neighbor down
        else:
            b[kc] -= vvbot      #bot BC

l = l.tocsr()

start = perf_counter()
v,info = cg(l,b,rtol=1e-6)
took = perf_counter() - start

print(f'CG took {took:.5f}s')
vv = v.reshape((nn,nn))
plt.imshow(vv,extent=(0,ll,0,ll),origin='lower')
plt.xlabel('x (m)')
plt.ylabel('y (m)')
plt.colorbar()
plt.show()
