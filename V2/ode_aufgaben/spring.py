from solvers import *
from time import time  # time() returns a float with the current time in s.
import matplotlib.pyplot as plt


def y_analytic(t, y0, dy0, m=1, k=1, d=0.1):
    delta = d/(2*m)
    omega_0 = np.sqrt(k/m)
    omega_d = np.sqrt(omega_0**2 - delta**2)

    return np.exp(-delta*t) * (
        ((dy0 + delta*y0) / omega_d) * np.sin(omega_d*t)
        + y0 * np.cos(omega_d*t)
    )

def f(t, x, m=1, k=1, d=0.1):
    x_1, x_2 = x
    return np.array([x_2, -(d/m) * x_2 - (k/m) * x_1]) # x_1' = y'' = - d/m x_1 - k/m x_2


fig, ax = plt.subplots(1, 2, figsize = (10, 4))
for idx, h in enumerate((0.01, 0.1)):
    t = np.linspace(0, 100, int(100 / h) + 1)
    print("h = " + str(h) + ":")

    x0 = np.array([1, 0]) # iv: y(0)=1 (Auslenkung), y'(0)=0 (Geschwindigkeit)

    for solver in [euler, implicit_euler, rk, ivp]:
        name = solver.__name__

        start = time()
        x_s = solver(f, t, x0)
        end = time()
        elapsed_time = end-start

        y_s = x_s[0, :] # only need position (1st component), don't need velocity (2nd component)

        y_exact = y_analytic(t, x0[0], x0[1])
        ax[idx].plot(t, np.abs(y_exact - y_s), label=name + ", ∆t=" + str(round(elapsed_time*1E3)) + "ms")

    ax[idx].set_title(f"h={h}")
    ax[idx].legend()

plt.tight_layout()
plt.show()
