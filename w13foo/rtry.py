"""rtry.py 12/8/26
try out random stuff"""
import numpy as np
from numpy import exp
import matplotlib.pyplot as plt

rng = np.random.default_rng(1234)

def step4(rng,steps):
    """returns (steps by 2) array of (dx,dy)'s"""
    direcs = rng.integers(4,size=steps)
    code = np.array(((1,0),(0,1),(-1,0),(0,-1)),dtype=float)
    return(code[direcs])

def stepg(rng,steps):
    """returns (steps by 2) array of (dx,dy)'s"""
    return rng.normal(size=(steps,2))

def stepc(rng,steps):
    """returns (steps by 2) array of (dx,dy)'s"""
    return rng.standard_cauchy(size=(steps,2))

def makewalk(rng,stepfunc,steps):
    """returns (steps+1 by 2) array"""
    walk = np.zeros((steps+1,2))
    wsteps = stepfunc(rng,steps)
    for s in range(steps):
        walk[s+1] = walk[s] + wsteps[s]
    return walk

WALKS = 10
STEPS = 30_000
for w in range(WALKS):
    walk = makewalk(rng,step4,STEPS)
    plt.plot(walk[:,0],walk[:,1])
    plt.title('step4')
plt.show()
for w in range(WALKS):
    walk = makewalk(rng,stepg,STEPS)
    plt.plot(walk[:,0],walk[:,1])
    plt.title('stepg')
plt.show()
for w in range(WALKS):
    walk = makewalk(rng,stepc,STEPS)
    plt.plot(walk[:,0],walk[:,1])
    plt.title('stepc')
plt.show()