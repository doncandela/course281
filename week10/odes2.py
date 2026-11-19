"""odes2.py 11/12/26"""
import numpy as np
from numpy import cos,sin
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

M = 0.1     # mass, kg
K = 4.      # spring constant (N/m)
GAMMA = 0.05   # damping (N-s/m)

X0 = 1.0     # initial position
V0 = 0.0     # initial velocy

TA = 0.0
TB = 5.0     # time domain (s)


# define the ODE
def fun2(t,xv):
    """derivative func"""
    x,v = xv
    dxdt = v
    f = -K*x - GAMMA*v
    dvdt = f/M
    return dxdt,dvdt

xv0 = X0,V0

# Solve with solve_ivp
nn = 500
ts = np.linspace(TA,TB,nn)
t_span = ts[0],ts[-1]
sol = solve_ivp(fun2,t_span,xv0,t_eval=ts)
xs = sol.y[0]
vs = sol.y[1]

plt.plot(ts,xs,label='x (m)')
plt.plot(ts,vs,label='v (m/s)')
plt.legend()
plt.xlabel('t')
plt.ylabel('x or v')
plt.show()


