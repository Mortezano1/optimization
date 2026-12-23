import io
from contextlib import redirect_stdout

import numpy as np
import matplotlib.pyplot as plt

# these scripts run their own examples on import, so hide their output and figures
with redirect_stdout(io.StringIO()):
    from Fibonacci_Search import Fibonacci_Search
    from Golden_Section_Search import Golden_Section_Search
    from Quadratic_Fit_Search import Quadratic_Fit_Search
plt.close('all')


def Record_Evaluations(f, method):
    """
    runs method(f) and returns every point at which f was evaluated, in order
    """
    points = []

    def recorded_f(x):
        points.append(x)
        return f(x)

    method(recorded_f)
    return points


if __name__ == '__main__':
    f = lambda x: 0.1 * x**2 - 2 * np.sin(x)   # unimodal over [0,4]
    a, b = 0, 4

    methods = {
        'Fibonacci':      lambda g: Fibonacci_Search(g, a, b, num_iter = 20, eps = 0.01,
                                                     plot_function = False, plot_best_sols = False),
        'Golden section': lambda g: Golden_Section_Search(g, a, b, num_iter = 20,
                                                          plot_function = False, plot_best_sols = False),
        'Quadratic fit':  lambda g: Quadratic_Fit_Search(g, [a, 1, b], accuracy = 1e-6,
                                                         plot_best_sols = False),
    }

    # reference minimum from a very fine grid
    f_min = f(np.linspace(a, b, 1_000_001)).min()

    plt.figure(figsize = (8,6), dpi = 100)
    for name, method in methods.items():
        points = Record_Evaluations(f, method)
        error = np.minimum.accumulate([f(x) for x in points]) - f_min
        error = np.maximum(error, 1e-12)        # keep zero errors visible on the log scale
        plt.semilogy(range(1, len(error)+1), error, 'o-', markersize = 3, label = name)
        print(f'{name:15s} evaluations = {len(points):3d}, final error = {error[-1]:.2e}')

    plt.title('Convergence race')
    plt.xlabel('Number of function evaluations')
    plt.ylabel('f(best point so far) - f_min')
    plt.legend()
    plt.grid(True, alpha = 0.3)
    plt.show()
