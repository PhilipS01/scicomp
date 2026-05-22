import sys,os
import numpy as np


def f1(t, y):
    return -y / 100


def f2(t, y):
    return (y - t) / 100


def f3(t, y):
    return np.array([y[1], y[2], 1.01])


tols = {"euler": (0, 1e-7),
        "implicit_euler": (0, 1e-7),
        "rk": (0, 1e-7),
        "ivp": (0, 1e-7)}  # IVP is highly dependent on the method. This here works for the default RK45.

results = {"euler": [(0.9999, 0.36541047286177814),
                     (1.0001, -67.33945663373751),
                     ([1.02, 2.03, 3.0101], [176668.50330000004, 5284.668350000001, 103.99999999999997])],
           "implicit_euler": [(0.9999000099990001, 0.37031570740278985),
                             (1.00009900990099, -70.92819541997142),
                             ([1.0203010099999998, 2.0301009999999997, 3.0101],
                              [190534.82329999996, 5419.331649999998, 103.99999999999997])],
           "rk": [(0.9999000049998333, 0.36787944133727674),
                  (1.0000995049834995, -69.1099008995516),
                  ([1.0201501683333334, 2.0300505, 3.0101],
                   [183534.33333333323, 5351.999999999998, 103.99999999999997])],
           "ivp": [(0.9999000049998333, 0.3679229902310681),
                   (1.0000995049834995, -69.11025640221435),
                   ([1.0201501683333334, 2.0300505, 3.0101], [183534.3333333332, 5352.000000000001, 104.0])]}

labels = ["1D, no time dependency",
          "1D with time dependency",
          "3D, no time dependency"]

y0s = [np.array([1.]),
       np.array([1.]),
       np.array([1., 2., 3.])]


def check(solvers, verbose=True):
    """Test each solver again 3 different functions.
    1. 1D, no time dependency.
    2. 1D, time dependency.
    3. 3D, no time dependency."""
    with np.printoptions(floatmode="unique"):
        h = 0.1
        t = np.arange(0, 10 + h / 2,
                      h) ** 2  # **2 to cover more situations. Actual applications are almost always linear.

        for solver in solvers:
            solvername = solver.__name__
            atol, rtol = tols[solvername]
            for (v1, vn), f, label, y0 in zip(results[solvername], (f1, f2, f3), labels, y0s):
                if verbose:
                    print(f"Testing {solvername} with function ({label}).")

                res = solver(f, t, y0)
                assert type(
                    res) == np.ndarray, f"The result of {solvername} with function ({label}) is of type {type(res)}. Expected: a numpy array"
                expectedShape = (3, len(t)) if f == f3 else (1, len(t))
                assert res.shape == expectedShape, f"The shape of {solvername} with function ({label}) is {res.shape}. Expected: {expectedShape}"
                assert (res[:, 0] == y0).all(), f"Cannot find y0 in {solvername} results with function ({label})."

                res1 = res[0, 1] if res.shape[0] == 1 else list(res[:, 1])
                resn = res[0, -1] if res.shape[0] == 1 else list(res[:, -1])

                assert np.isclose(res[:, 1], v1, rtol=rtol,
                                  atol=atol).all(), f"{solvername} result with function ({label}) after 1 step is {res1}. Expected: {v1}"
                assert np.isclose(res[:, -1], vn, rtol=rtol,
                                  atol=atol).all(), f"{solvername} result with function ({label}) after last step is {resn}. Expected: {vn}"