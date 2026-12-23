# Results and comparison

Plots produced by the example in each script. Methods are grouped by author.

## Summary

| Method | Author | Variables | Test function and range / start | Result |
| --- | --- | --- | --- | --- |
| Bracketing | AlirezaEnergy | 1 | `max(-x³, x² - 150)`, start -2 | interval (4.536, 5.928) |
| Fibonacci | AlirezaEnergy | 1 | `0.1x² - 2 sin x`, [-10, 10], 10 iterations | x = 1.349, f = -1.769 |
| Golden section | AlirezaEnergy | 1 | `0.1x² - 2 sin x`, [-10, 10], 10 iterations | x = 1.378, f = -1.773 |
| Quadratic fit | AlirezaEnergy | 1 | `x⁴ - 14x³ + 60x² - 70x`, start [0, 1, 2] | x = 0.7815, f = -24.3696 |
| Nelder-Mead | Morteza Kolivandi | 2 | Himmelblau, start [-4, -1] | x = (-3.779, -3.283), f ≈ 0 |
| Gradient descent | Morteza Kolivandi | 2 | `x1² + 10 x2²`, start [-9, 2] | depends on the learning rate |

These examples use different functions and settings, so the rows above are not a ranking. See [the direct comparison](#direct-comparison) for that.

`0.1x² - 2 sin x` has its minimum at x ≈ 1.4276 (f ≈ -1.7757). It has several local minima over [-10, 10], while these methods assume a unimodal function. They reach the global one in this example, which is not guaranteed in general.

## Original methods, by AlirezaEnergy

### Bracketing

![Bracketing](results/Bracketing_Search_1.png)

### Fibonacci search

| Search points | Best solutions |
| --- | --- |
| ![Fibonacci search](results/Fibonacci_Search_1.png) | ![Fibonacci best solutions](results/Fibonacci_Search_2.png) |

### Golden section search

| Search points | Best solutions |
| --- | --- |
| ![Golden section search](results/Golden_Section_Search_1.png) | ![Golden section best solutions](results/Golden_Section_Search_2.png) |

### Quadratic fit search

![Quadratic fit search](results/Quadratic_Fit_Search_1.png)

## Added methods, by Morteza Kolivandi

### Nelder-Mead

The first 25 iterations:

![Nelder-Mead](results/Nelder_Mead.gif)

### Gradient descent

![Gradient descent](results/Gradient_Descent_1.png)

| Learning rate | Iterations | Final f | Behaviour |
| --- | --- | --- | --- |
| 0.01 | 100 (limit) | 1.4 | slow |
| 0.08 | 96 | 2.3e-13 | converges |
| 0.095 | 100 (limit) | 2.8e-08 | zigzags |
| 0.105 | 100 (limit) | 7.6e+09 | diverges |

## Direct comparison

Fibonacci, golden section and quadratic fit on the same function, `0.1x² - 2 sin x` over [0, 4].

![Comparison](results/Methods_Comparison_1.png)

| Method | Function evaluations | Final error in f |
| --- | --- | --- |
| Fibonacci | 20 | 3.4e-08 |
| Golden section | 41 | 6.4e-10 |
| Quadratic fit | 25 | ≤ 1e-12 |

- The golden section implementation recomputes both points in every iteration. The textbook method reuses one of them, which needs about half as many evaluations.
- This is a single smooth test function, so the ranking may differ on other functions.
