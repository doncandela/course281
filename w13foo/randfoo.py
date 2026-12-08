"""randfoo.py 12/8/26
try out random stuff"""
import numpy as np
from numpy import exp
import matplotlib.pyplot as plt

XMIN,XMAX,YMIN,YMAX = -10,10,-10,10  # search domain
X0,Y0 = -7,7    # search starting point
def eebowl(x,y):
    """bowl-shaped target func"""
    return x**2 + y**2

# For a function with many minima make list of where to put them and how deep.
DIPS = []   # will make list of (xd,yd,eed)'s
rngd = np.random.default_rng(1234)    # seeded so get same func every time
for xd in range(-8,9,2):
    for yd in range(-8,9,2):
        if(xd==0 and yd==0):
            eed = 0.0
        else:
            eed = rngd.uniform(0.1,0.3)
        DIPS.append((xd,yd,eed))
def eedip(x,y):
    ee = 1.0
    for xd,yd,eed in DIPS:
        ee *= 1 - (1-eed)*exp(-(x-xd)**2 - (y-yd)**2)
    return ee
        
    

def indom(x,y):
    """Returns True if x,y in search domain."""
    if x>XMIN and x<XMAX and y>YMIN and y<YMAX:
        return True
    return False

def stepdown(rng,eefunc,xlast,yast,eelast):
    """Take a random step"""
    dx,dy = rng.standard_cauchy(size=2)
    xnew,ynew = xlast+dx,ylast+dy
    if not indom(xnew,ynew):
        return(xlast,ylast,eelast)
    eenew = eefunc(xnew,ynew)
    if eenew<eelast:
        return(xnew,ynew,eenew)
    return(xlast,ylast,eelast)


# Do random walk with stepran.
STEPS = 1_000
eefunc = eedip
rng = np.random.default_rng()
xws = [X0]
yws = [Y0]
eews = [eefunc(X0,Y0)]
for step in range(STEPS):
    xlast,ylast,eelast = xws[-1],yws[-1],eews[-1]
    xnew,ynew,eenew = stepdown(rng,eefunc,xlast,ylast,eelast)
    xws.append(xnew)
    yws.append(ynew)
    eews.append(eenew)

# Plot energy(stes).
plt.plot(eews,'r-')
plt.xlabel('step')
plt.ylabel('E(x,y)')
plt.title(f'Final E = {eews[-1]:.6f}')
plt.yscale('log')
plt.show()

# Compute target func...
xs = np.linspace(XMIN,XMAX,100)
ys = np.linspace(YMIN,YMAX,100)[:,np.newaxis]
ees = eefunc(xs,ys)
# ..and plot it. Density plot:
plt.imshow(ees,origin='lower',extent=(XMIN,XMAX,YMIN,YMAX))
plt.xlabel('x')
plt.ylabel('y')
plt.colorbar()
plt.plot(xws,yws,'r-')
plt.show()
# Surface plot:
ax = plt.axes(projection='3d')
ax.plot_surface(xs,ys,ees,alpha=0.3)
ax.plot(xws,yws,eews,'r-')
plt.xlabel('x')
plt.ylabel('y')
plt.show()

