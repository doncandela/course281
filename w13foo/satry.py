"""satry.py 12/10/26
try out random stuff"""
import numpy as np
from numpy import exp
import matplotlib.pyplot as plt

XMIN,XMAX,YMIN,YMAX = -10,10,-10,10
X0,Y0 = -7,7

def outdom(x,y):
    if x<XMIN or x>XMAX or y<YMIN or y>YMAX:
        return True
    return False

def eebowl(x,y):
    return x**2 + y**2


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

def ploteews(eews):
    plt.plot(eews,'r-')
    plt.yscale('log')
    plt.show()

def plotee(eefunc,xws,yws,eews):
    xs = np.linspace(XMIN,XMAX,100)
    ys = np.linspace(YMIN,YMAX,100)[:,np.newaxis]
    ees = eefunc(xs,ys)
    # density #
    plt.imshow(ees,origin='lower',extent=(XMIN,XMAX,YMIN,YMAX))
    plt.colorbar()
    plt.plot(xws,yws,'r-')
    plt.plot(xws[-1],yws[-1],'y*')
    plt.show()
    # surf
    ax = plt.axes(projection='3d')
    ax.plot_surface(xs,ys,ees,alpha=0.5)
    ax.plot(xws,yws,eews,'r-')
    ax.plot(xws[-1],yws[-1],eews[-1],'y*')
    plt.show()


eefunc = eebowl
rng = np.random.default_rng()
STEPS = 1_000
xws = [X0]
yws = [Y0]
eews = [eefunc(X0,Y0)]
for s in range(STEPS):
    xlast,ylast,eelast = xws[-1],yws[-1],eews[-1]
    xnew,ynew,eenew = stepdown(rng,eefunc,xlast,ylast,eelast)
    xws.append(xnew)
    yws.append(ynew)
    eews.append(eenew)

ploteews(eews)
plotee(eefunc,xws,yws,eews)

print(xws)