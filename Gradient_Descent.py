import numpy as np
import matplotlib.pyplot as plt

def Gradient_Descent(grad, x_init, learning_rate, tol = 1e-6, max_iter = 100):
    """
    grad:           gradient of the function to be minimized.
    x_init:         initial point of search.
    learning_rate:  step size multiplier.
    tol:            stop when the gradient norm is smaller than this.
    max_iter:       maximum number of iterations.

    returns the path of visited points (one row per iteration)
    """
    x = np.array(x_init, dtype = float)
    path = [x]
    for _ in range(max_iter):
        g = grad(x)
        if np.linalg.norm(g) < tol:
            break
        x = x - learning_rate * g
        path.append(x)

    return np.array(path)


def Plot_Learning_Rates(f, grad, x_init, learning_rates, x_range, y_range):
    """
    one contour plot with the path of the search for each learning rate
    """
    X, Y = np.meshgrid(np.linspace(*x_range, 300), np.linspace(*y_range, 300))
    Z = f(np.array([X, Y]))

    fig, axes = plt.subplots(1, len(learning_rates), figsize = (4*len(learning_rates), 4),
                             dpi = 100, squeeze = False)
    for ax, lr in zip(axes[0], learning_rates):
        path = Gradient_Descent(grad, x_init, lr)
        ax.contour(X, Y, Z, levels = 20, cmap = 'viridis')
        ax.plot(path[:,0], path[:,1], 'o-', c = 'r', markersize = 3)
        ax.set_xlim(x_range)
        ax.set_ylim(y_range)
        ax.set_title(f'lr = {lr}, f = {f(path[-1]):.2g}')
    fig.tight_layout()

    return fig


if __name__ == '__main__':
    # an elongated bowl: gradient descent diverges here if learning_rate > 0.1
    f = lambda x: x[0]**2 + 10 * x[1]**2
    grad = lambda x: np.array([2 * x[0], 20 * x[1]])

    Plot_Learning_Rates(f, grad, x_init = [-9, 2], learning_rates = [0.01, 0.08, 0.095, 0.105],
                        x_range = (-10,10), y_range = (-4,4))
    plt.show()
