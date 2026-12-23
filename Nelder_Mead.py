import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def Nelder_Mead(f, x_init, step = 1.0, tol = 1e-6, max_iter = 200):
    """
    f:          multivariate function to be minimized (takes a numpy array).
    x_init:     initial point of search.
    step:       size of the initial simplex.
    tol:        stop when the simplex and its function values are this close.
    max_iter:   maximum number of iterations.

    returns the best point, its value and the simplex of every iteration
    """
    n = len(x_init)
    simplex = [np.array(x_init, dtype = float)]
    for i in range(n):
        point = simplex[0].copy()
        point[i] += step
        simplex.append(point)

    history = []
    for _ in range(max_iter):
        simplex.sort(key = f)
        history.append(np.array(simplex))

        best, worst = simplex[0], simplex[-1]
        size = max(np.linalg.norm(p - best) for p in simplex[1:])
        if size < tol and abs(f(worst) - f(best)) < tol:
            break

        centroid = np.mean(simplex[:-1], axis = 0)
        reflected = centroid + (centroid - worst)

        if f(reflected) < f(best):                 # very good direction => try going further
            expanded = centroid + 2 * (centroid - worst)
            simplex[-1] = expanded if f(expanded) < f(reflected) else reflected
        elif f(reflected) < f(simplex[-2]):        # good enough
            simplex[-1] = reflected
        else:                                      # contract towards the better side
            target = reflected if f(reflected) < f(worst) else worst
            contracted = centroid + 0.5 * (target - centroid)
            if f(contracted) < f(target):
                simplex[-1] = contracted
            else:                                  # shrink everything towards the best point
                simplex = [best + 0.5 * (p - best) for p in simplex]

    best = min(simplex, key = f)
    return best, f(best), history


def Animate_Simplex(f, history, x_range, y_range, interval = 300):
    """
    draws the movement of the triangle on the contour of a two-variable function
    """
    X, Y = np.meshgrid(np.linspace(*x_range, 300), np.linspace(*y_range, 300))
    Z = f(np.array([X, Y]))

    fig, ax = plt.subplots(figsize = (8,6), dpi = 100)
    ax.contour(X, Y, Z, levels = np.logspace(-1, 3, 25), cmap = 'viridis')
    triangle = plt.Polygon(history[0], closed = True, facecolor = 'red', alpha = 0.4, edgecolor = 'red')
    ax.add_patch(triangle)
    ax.set_xlabel('x1')
    ax.set_ylabel('x2')

    def update(i):
        triangle.set_xy(history[i])
        ax.set_title(f'Nelder-Mead: iteration {i}')
        return (triangle,)

    return FuncAnimation(fig, update, frames = len(history), interval = interval)


if __name__ == '__main__':
    # Himmelblau's function: it has four minima, so try different starting points
    f = lambda x: (x[0]**2 + x[1] - 11)**2 + (x[0] + x[1]**2 - 7)**2

    Minimizer, Minimum, history = Nelder_Mead(f, x_init = [-4, -1])
    print(f'Minimizer = {np.round(Minimizer,4)}, Minimum = {round(Minimum,6)}')

    animation = Animate_Simplex(f, history, x_range = (-5,5), y_range = (-5,5))
    plt.show()
