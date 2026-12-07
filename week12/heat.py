"""heat.py 12/1/26
heat equation"""
import numpy as np
import matplotlib.pyplot as plt

TLEFT = 100.
TRIGHT = 200.
TBAR = 25.      # boundary and intial temps (deg C)
D = 4e-6         # diffusivity, steel (m^2/s)
L = 0.1         # bar length (m)
N = 100          # space points
XI = 0.6        # dim. time step
TPLOTS = 0.,10.,30.,100.,300.,1000.

tt = TBAR*np.ones(N)   # temp array
tt[0] = TLEFT
tt[-1] = TRIGHT    # set IC and BC

a = L/(N-1)    # space step
h = a**2*XI/D  # time step

# Make list of time steps at which to plot
jplots =[int(tplot/h) for tplot in TPLOTS]

steps = max(jplots)+1
print(f'time step = {h:.6f} s doing {steps} steps')

xs = np.linspace(0,L,N)
for j in range(steps):
    if j in jplots:
        plt.plot(xs,tt,label=f'{j*h:.0f} s')
    tt[1:-1] += XI*(tt[:-2] + tt[2:] - 2*tt[1:-1])
plt.xlabel('x (m)')
plt.ylabel('T (deg C)')
plt.title(f'xi = {XI}')
plt.legend()
plt.show()
