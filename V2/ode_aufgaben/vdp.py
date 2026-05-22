from solvers import *
from matplotlib.backend_bases import MouseButton


# Spyder does not create interactive plots by default.
# There is a setting for the graphics backend that must be changed to "automatic" to solve this exercise in Spyder:
#   https://stackoverflow.com/questions/23585126/how-do-i-get-interactive-plots-again-in-spyder-ipython-matplotlib


# There are many global variables around here.
# The callback functions onclick and onpress do not support additional data, so they have to rely on those.
# We could technically hack our way around it, but it would take some effort.
#
# Regarding the global keyword:
#  Without global:
#    def f():
#      print(x)  # Uses global x.
#      x = 5  # A new local variable x is now created. The global x cannot be accessed anymore.
#  With global:
#        def f():
#      global x
#      x = 7  # Global x is now 7.


def sca(i):
    """Set current axes to i."""
    plt.sca(plt.gcf().axes[i])


def f(t, x):
    x_1, x_2 = x
    return np.array([x_2, mu*(1-(x_1**2)) * x_2 + F*np.sin(omega*t) - x_1])

# Get some values for y with some initial values for mu,F,omega and y0.
t = np.arange(0, 30, 0.01)
y0 = np.array([1., 0])
mu = 1.
F = 0.
omega = 1.
y = ivp(f, t, y0)

plt.subplots(1, 3, figsize=(25,10))
# Keep track of all plotted lines.
# All further plotting is then done by modifying their underlying data instead of plt.plot.
lines = []
sca(0)
LIMIT = 10
lines += plt.plot(y[0], y[1])
plt.xlim(-LIMIT, LIMIT)
plt.ylim(-LIMIT, LIMIT)
sca(1)
lines += plt.plot(t, y[0])
plt.ylim(-LIMIT, LIMIT)
sca(2)
lines += plt.plot(t, y[1])
plt.ylim(-LIMIT, LIMIT)

plt.gcf().axes[0].set_xlabel("x'")
plt.gcf().axes[0].set_ylabel("x''")
plt.gcf().axes[1].set_xlabel("t")
plt.gcf().axes[1].set_ylabel("x'")
plt.gcf().axes[2].set_xlabel("t")
plt.gcf().axes[2].set_ylabel("x''")

def param_string():
    """Return string with values of all interactable parameters."""
    return "y0=(%g,%g)\nmu=%g\nF=%g\nomega=%g" % (y0[0], y0[1], mu, F, omega)


# Draw text at the bottom left of the currently selected axes (the rightmost plot due to the most recent Sca call).
text = plt.text(0.01, 0.01, param_string(), transform=plt.gca().transAxes)


def redraw():
    """Solve the IVP again with the current parameters, then update each line and the text, then draw."""
    # Solve IVP again.
    # Each line data can be updated through line.set_xdata(newData). Same for ydata. lines is a global list of all lines.
    # Text can be updated with text.set_text(newText).
    # At the end, the lines of the current figure can be redrawn with plt.gcf().canvas.draw().
    y = ivp(f, t, y0)

    lines[0].set_xdata(y[0]) # x_1' = x'   velocity
    lines[0].set_ydata(y[1]) # x_2' = x''  acceleration

    lines[1].set_xdata(t)    #             time
    lines[1].set_ydata(y[0]) #             velocity

    lines[2].set_xdata(t)    #             time
    lines[2].set_ydata(y[1]) #             acceleration

    text.set_text(param_string())
    plt.gcf().canvas.draw()


def onclick(event):
    global y0  # Any function can read global variables. This allows us to write to them.

    # Debug info: Get an overview of what's inside an object with vars(object).
    for k in sorted(vars(event)):
        print(k, "=", str(vars(event)[k]))
    print()

    # Check for desired input, then update y0 and redraw.
    if str(vars(event)["inaxes"]) == "Axes(0.125,0.11;0.227941x0.77)":
        y0 = np.array([vars(event)["xdata"], vars(event)["ydata"]])
        redraw()


def onpress(event):
    global F, mu, omega

    # Debug info: Get an overview of what's inside an object with vars(object).
    for k in sorted(vars(event)):
        print(k, "=", vars(event)[k])
    print()
    # Check for desired input, then update mu or F or omega and redraw.
    key = str(vars(event)["key"])
    if key == "x":
        mu += .1
    elif key == "y":
        mu -= .1

    if key == "v":
        F += .1
    elif key == "c":
        F -= .1

    if key == "n":
        omega += .1
    elif key == "b":
        omega -= .1

    redraw()


# Register the onclick and onpress.
plt.gcf().canvas.mpl_connect("button_press_event", onclick)
plt.gcf().canvas.mpl_connect("key_press_event", onpress)
plt.show()
