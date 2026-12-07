"""wave.py 12/3/26
wave equation"""
import numpy as np
from numpy import exp
import matplotlib.pyplot as plt

V = 10.        # wave speed (m/s)
L = 20.         # space length (m)
N = 100          # space points
XI = 0.25        # dim. time step
TPLOTS = 0.,0.5, 1.0, 1.5
TPLOTS = np.linspace(0,1.5,20)
XC = 10.        # initial disturbance location

def f0g0(x):
    """Computes ICs, return f(x,0),f(g,0)"""
    f0 = exp(-(x-XC)**2)
    g0 = 0.*x
    return f0,g0

a = L/(N-1)   # space step
h = XI*a/V
print(f'for xi={XI} time step = {h:.6f}')

# Make x, f, g arrays #
x = np.linspace(0,L,N)
f,g = f0g0(x)
# ftemp = np.zeros_like(f)

# set BC
f[0] = 0
f[-1] =0
g[0] = 0
g[-1] = 0

# Make list of time steps at which to plot
jplots =[int(tplot/h) for tplot in TPLOTS]

steps = max(jplots)+1
print(f'time step = {h:.6f} s doing {steps:,} steps')

xs = np.linspace(0,L,N)
hva2 = h*(V/a)**2
for j in range(steps):
    if j in jplots:
        plt.plot(xs,f,label=f'{j*h:.2f} s')
    # ftemp[:] = f
    f[1:-1] += h*g[1:-1]
    g[1:-1] += hva2*(f[:-2] + f[2:] - 2*f[1:-1])
plt.xlabel('x (m)')
plt.ylabel('f')
plt.title(f'xi = {XI}')
plt.legend()
plt.show()
