"""randfoo.py 12/7/26
try out random stuff"""
import numpy as np
from numpy import exp
import matplotlib.pyplot as plt

rng = np.random.default_rng()
# xs = rng.standard_cauchy(size=1_000_000)
# plt.hist(xs,bins=np.linspace(-5,5,100))
# plt.show()

def steps4(rng,steps):
    """Returns a (steps by 2) float array
    with each row giving dx,dy for a
    unit step in on of 4 randomly-chosen directions.
    """
    # get array of randoms in 0,1,2,3.
    direcs = rng.integers(4,size=steps)
    # make array to translate integer 0,1,2,3 to dx,dy.
    ddd = np.array(((1,0),(0,1),(-1,0),(0,-1)),dtype=float)
    # Use "integer array indexing" to to the translation
    return ddd[direcs]

def makewalk(rng,stepsfunc,steps):
    """returns (steps+1 by 2) float array giving (x,y)'s
    for a steps-step random walk starting at (0,0).
    """
    wsteps = stepsfunc(rng,steps)
    walk = np.zeros((steps+1,2))
    for step in range(steps):
        walk[step+1] = walk[step] + wsteps[step]
    return walk

WALKS = 10
STEPS = 100
for w in range(WALKS):
    walk = makewalk(rng,steps4,STEPS)
    plt.plot(walk[:,0],walk[:,1])
plt.title(f'{WALKS} {STEPS}-step walks using steps4')
plt.axis('equal')
plt.show()

for w in range(WALKS):
    walk = makewalk(rng,steps4,STEPS)
    plt.plot(walk[:,0],walk[:,1])
plt.title(f'{WALKS} {STEPS}-step walks using steps4')
# plt.axis('equal')
plt.show() 

