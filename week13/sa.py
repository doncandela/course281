"""sa.py  simulated annealing 12/10/26"""
import numpy as np
from numpy import exp
import matplotlib.pyplot as plt

XMIN,XMAX,YMIN,YMAX = -10,10,-10,10   # domain of target function
X0,Y0 = -7,7                          # starting guess

def outdom(x,y):
    """Returns True if outside domain"""
    if x<XMIN or x>XMAX or y<YMIN or y>YMAX:
        return True
    return False

def eebowl(x,y):
    return x**2 + y**2

DIPS = []  # list of (xdip,ydip,eedip)
rngd = np.random.default_rng(1234)
for xdip in range(-8,9,2):
    for ydip in range(-8,9,2):
        if xdip==0 and ydip==0:
            eedip = 0.
        else:
            eedip = rngd.uniform(.1,.3)
        DIPS.append((xdip,ydip,eedip))    
def eedips(x,y):
    ee = 1.
    for xdip,ydip,eedip in DIPS:
        ee *= 1 - (1-eedip)*exp(-(x-xdip)**2 - (y-ydip)**2)
    return ee

def stepdown(rng,eefunc,xlast,ylast,eelast):
    """Returns xnew,ynew,eenew"""
    dx,dy = rng.standard_cauchy(size=2)
    xnew,ynew = xlast+dx,ylast+dy
    if outdom(xnew,ynew):
        return xlast,ylast,eelast
    eenew = eefunc(xnew,ynew)
    if eenew <= eelast:
        return xnew,ynew,eenew
    return xlast,ylast,eelast

def stepmet(rng,eefunc,xlast,ylast,eelast,tt):
    """Returns xnew,ynew,eenew"""
    dx,dy = rng.standard_cauchy(size=2)
    xnew,ynew = xlast+dx,ylast+dy
    if outdom(xnew,ynew):
        return xlast,ylast,eelast
    eenew = eefunc(xnew,ynew)
    if eenew <= eelast:
        return xnew,ynew,eenew
    pkeep = exp(-(eenew-eelast)/tt)
    if rng.random()<pkeep:
         return xnew,ynew,eenew     
    return xlast,ylast,eelast

def ploteews(eews,ttws):
    plt.plot(eews,'r-',label='E')
    plt.plot(ttws,label='T')
    plt.xlabel('step')
    plt.ylabel('E(x,y)')
    plt.yscale('log')
    plt.show()

def plotee(eefunc,xws,yws,eews):
    """Makes plots of target function"""
    xs = np.linspace(XMIN,XMAX,100)
    ys = np.linspace(YMIN,YMAX,100)[:,np.newaxis]
    ees = eefunc(xs,ys)
    # density plot
    plt.imshow(ees,origin='lower',extent=(XMIN,XMAX,YMIN,YMAX))
    plt.plot(xws,yws,'r-')
    plt.plot(xws[-1],yws[-1],'y*')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title(f'E(x,y) = {eefunc.__name__}')
    plt.colorbar()
    plt.show()
    # surface plot
    ax = plt.axes(projection='3d')
    ax.plot_surface(xs,ys,ees,alpha=0.5)
    ax.plot(xws,yws,eews,'r-')
    ax.plot(xws[-1],yws[-1],eews[-1],'y*')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()

# Do the RW
rng = np.random.default_rng()
eefunc = eedips
TSTART = 1.
TEND = 0.01
TAU = 1_000   # cooling rate (steps)
xws = [X0]
yws = [Y0]
eews = [eefunc(X0,Y0)]
ttws = [TSTART]
while ttws[-1]>TEND:
    xlast,ylast,eelast = xws[-1],yws[-1],eews[-1]
    xnew,ynew,eenew = stepmet(rng,eefunc,xlast,ylast,eelast,ttws[-1])
    ttnew = TSTART*exp(-len(xws)/TAU)
    xws.append(xnew)
    yws.append(ynew)
    eews.append(eenew)
    ttws.append(ttnew)

ploteews(eews,ttws)
plotee(eefunc,xws,yws,eews)
