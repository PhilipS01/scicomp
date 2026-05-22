import numpy as np
import matplotlib.pyplot as plt
from solvers import *

# Solving DAEs actually requires K_{n+1}, which in our case contains g(phi3_{n+1}).
# At step size 1e-7 the solution should look like the curves in the Skript zum 1. Praktikumsversuch.

u_s = 0.25
G   = 1
L   = 2E-3
C   = 100E-9

def g(phi_3):
    return 1.80048 - 8.766 * phi_3 + 10.8 * phi_3**2

def f(t, x):
    # Aus den ersten zwei Zeilen folgt i_1 = -i_2,
    # aus der letzten Zeile folgt phi_1 = u_s.
    #
    # Zeile 3 umstellen nach phi_3 liefert erste ODE,
    # Zeile 4 umstellen nach i_1 und einsetzen der ersten Zeile mit phi_1=u_2 und i_2=-i_1 liefert zweite ODE.
    phi_3, i_1 = x
    return np.array([
            (i_1 - g(phi_3) * phi_3) / C,
            (u_s - i_1/G - phi_3)/L
        ])

hs = [1E-6, 1E-7, 1E-8]
fig, ax = plt.subplots(1, len(hs), figsize = (10, 4))
for idx, h in enumerate(hs):
    t = np.linspace(0, 0.005, int(0.005 / h) + 1)
    print("h = " + str(h) + ":")

    x0 = np.array([0, 0]) # iv

    for solver in [euler, implicit_euler, rk, ivp]:
        name = solver.__name__

        x_s = solver(f, t, x0)

        # Einarbeitung der o.g. algebraischen Bedingungen für Gesamtlösungsvektor
        phi_1 = np.full_like(x_s[0,:], u_s)
        phi_2 = np.full_like(x_s[0,:], u_s) - x_s[1,:]/G
        i_2 = -x_s[1,:]
        y = np.vstack([phi_1, phi_2, x_s, i_2]) # finale Lösung

        ax[idx].plot(t, y[2,:], label=name)

    ax[idx].set_title(f"h={h}")
    ax[idx].legend()

plt.tight_layout()
plt.show()

# konvergiert ab Schrittweite 1E-7
