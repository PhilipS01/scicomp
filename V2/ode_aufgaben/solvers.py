import sys, os
import numpy as np
from scipy.optimize import root
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from check import check

RK4_TABLEAU = [
    [[], [0.5], [0, 0.5], [0, 0, 1]],
    np.array([1 / 6., 1 / 3., 1 / 3., 1 / 6.]),
    np.array([0, 0.5, 0.5, 1])
]


def euler(f, ts, y0):
    """Solve the first-order ODE: y'(t)=f(t,y), y(ts[0])=y0
    Return an array with one row for each component of y(t), solved at each time point t in ts."""
    # Steps:
    #  1: Create a list to store y values. The list should contain y0.
    #  2: Loop over ts and append new y values. The step size is the difference between adjacent values of ts.
    #  3: Turn the list into an array and return it.
    y_sol = [y0]
    for idx in range(len(ts)-1):
        t_j = ts[idx]
        t_j_1 = ts[idx+1]
        # last solution
        y_j = y_sol[idx]
        # next solution (explicit euler step)
        y_sol.append(y_j + (t_j_1 - t_j) * f(t_j, y_j))

    return np.array(y_sol).transpose()


def implicit_euler(f, ts, y0):
    """Like Euler but using an implicit scheme."""
    # The structure is the same as Euler, but new y values are defined implicitly via g(ynew) = 0 which must be solved with root.
    y_sol = [y0]
    for idx in range(len(ts)-1):
        t_j = ts[idx]
        t_j_1 = ts[idx+1]
        h = (t_j_1 - t_j)
        # last solution
        y_j = y_sol[idx]
        # explicit euler as good initial guess
        x0 = y_j + h * f(t_j, y_j)
        # implicit euler step
        y_sol.append(root(fun=(lambda y: h*f(t_j_1, y) - y + y_j), x0=y_j).x)

    return np.array(y_sol).transpose()


def ivp(f, ts, y0, method="RK45"):
    """Call solve_ivp and return an array with one row for each component of y(t)."""
    # So far we can call Euler(f, ts, y0) and ImplicitEuler(f, ts, y0) in the same way,
    # but directly calling solve_ivp(f, ts, y0) will NOT work as expected.
    # So we define IVP(f, ts, y0) to handle the details of calling solve_ivp.
    return solve_ivp(f,[ts[0],ts[-1]], y0, method=method, t_eval=ts).y


def rk(f, ts, y0, tableau=None):
    """Like Euler but using Runge-Kutta with the Butcher tableau given."""
    if tableau is None:
        tableau = RK4_TABLEAU

    A, B, C = tableau

    ks = np.zeros((len(B), len(y0)))
    # In each time step, fill out all elements of ks. Then use them to calculate y.
    # The nth column of k corresponds to the nth dimension of y.
    #
    # A matrix multiplication handles this case just nicely. Consider y with three dimensions:
    #                [k11 k12 k13]
    #   [a11, a12] @ [k21 k22 k23] = [a11 k11 + a12 k21,   a11 k12 + a12 k22,   a11 k13 + a12 k23]
    #
    # More generally:
    #   A[i,0]*ks[0] + A[i,1]*ks[1] + ...
    # is the same as
    #   A[i] @ ks[:i]
    #
    # Similarly: sum(B[i]*ks[i]) = b@ks

    y_sol = [y0]
    for idx in range(len(ts)-1):
        t_j = ts[idx]
        t_j_1 = ts[idx+1]
        h = t_j_1 - t_j
        for s in range(len(B)):
            ks[s] = f(t_j + C[s]*h, y_sol[idx] + h*(A[s]@ks[:s]))
        y_sol.append(y_sol[idx] + h * np.dot(B,ks))

    return np.array(y_sol).transpose()


# This code block runs only when solvers.py is executed directly, not when imported from elsewhere.
if __name__ == "__main__":
    # The solver functions must pass these checks.
    # The required tolerance of 1e-7 is a billion times above machine precision.
    # So if a solver fails here, machine precision is not to blame.
    check([euler, implicit_euler, ivp, rk], verbose=True)

    tracker = []

    def f(t, y):
        """The ODE function itself. f = dy/dt"""
        # The (global variable) tracker should be accessed and modified (but not created!) inside this function.
        tracker.append((t, y))
        return -y


    fig, ax = plt.subplots(1, 2, figsize=(10, 4))

    # Create the plots and update tracker.
    y0 = np.array([1.])
    for h in (0.01, 0.1):
        print("h = " + str(h) + ":")
        t = np.linspace(0, 10, int(10 / h) + 1)

        for solver in (euler, implicit_euler, ivp, rk):
            tracker.clear()
            solvername = solver.__name__
            # Inside this loop we have access to solver (a function, e.g. Euler) and solvername (a string, e.g. "Euler").
            # Use solver to get the results and compare with true solution.
            y_s = solver(f, t, y0).flatten()
            print(solvername, "made", len(tracker), "function calls (tracker size)")
            ax[0].plot(np.abs(np.exp(-t) - y_s), t, label=solvername + ", h=" + str(h))

    # Plot RK tracker as well. The tracker data here should correspond to (h=0.1, RK) because that was the last iteration.
    tracker_t = [p[0] for p in tracker]
    tracker_y = [p[1] for p in tracker]
    ax[1].plot(tracker_t, tracker_y, marker="x", label="rk tracker")
    ax[1].scatter(t, y_s, s=80, color="red", label="RK-Lösung")
    plt.text(2, 0.95, f"len(tracker) = {len(tracker)} {">" if len(tracker) > len(y_s) else "<"} {len(y_s)} = len(y)")

    # We want to focus on the first few points in the data.
    ax[0].set_title("Solver errors")
    ax[1].set_title("RK and function calls (tracker), h=0.1")
    ax[1].set_xlim(-0.003, 0.103)
    ax[1].set_ylim(0.9, 1.003)
    ax[0].legend()
    ax[1].legend()

    plt.tight_layout()
    plt.show()
