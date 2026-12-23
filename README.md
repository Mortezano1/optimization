# optimization

Python code for optimization algorithms (univariate and multivariate) and optimization modeling with Pyomo.

## Contributions

| Author | Contribution |
| --- | --- |
| [AlirezaEnergy](https://github.com/AlirezaEnergy) | Original repository: univariate search methods, Pyomo notebooks, examples and energy system models |
| Morteza Kolivandi ([@Mortezano1](https://github.com/Mortezano1)) | Nelder-Mead animation, gradient descent learning-rate demo, convergence comparison and this README |

## Original work, by AlirezaEnergy

### Univariate search methods

| File | Method |
| --- | --- |
| [`Bracketing_Search.py`](Bracketing_Search.py) | Finds an interval that contains the minimizer |
| [`Fibonacci_Search.py`](Fibonacci_Search.py) | Fibonacci search |
| [`Golden_Section_Search.py`](Golden_Section_Search.py) | Golden section search |
| [`Quadratic_Fit_Search.py`](Quadratic_Fit_Search.py) | Quadratic fit search |

### Pyomo notebooks ([`pyomo/`](pyomo))

| Notebook | Topic |
| --- | --- |
| `pyomo_1` | Concrete and abstract LP models |
| `pyomo_2` | A nonlinear model and its linearization |
| `pyomo_3`, `pyomo_4` | Model components |
| `pyomo_5` | Warehouse location problem |
| `pyomo_6` | Solver options and results |
| `pyomo_7` | Nonlinear programming |
| `pyomo_8` | Structured models with blocks |
| `pyomo_9` | Timing and profiling |
| `pyomo_10` | Abstract vs. concrete models |
| `pyomo_11` | Semi-continuous variables |
| `pyomo_12` | Differential-algebraic equations |
| `pyomo_13` | Complementarity constraints (MPEC) |

### Examples and applications

- [`pyomo/Examples/`](pyomo/Examples): travelling salesman, n-queens, shortest path and unit commitment
- [Eco-environmental power network](pyomo/EcoEnvironmental%20Power%20Network%20MILP%20Optimization%20Model): MILP model with data, results and solver installation guides
- [Role of EVs in multicarrier energy systems](pyomo/Role%20of%20EVs%20in%20Multicarrier%20energy%20systems): deterministic and stochastic models

## Additions, by Morteza Kolivandi

| File | What it does |
| --- | --- |
| [`Nelder_Mead.py`](Nelder_Mead.py) | Nelder-Mead method, animated on the contour of Himmelblau's function |
| [`Gradient_Descent.py`](Gradient_Descent.py) | Gradient descent paths for different learning rates |
| [`Methods_Comparison.py`](Methods_Comparison.py) | Compares Fibonacci, golden section and quadratic fit search by number of function evaluations (uses the original implementations) |

## Results

Plots and a comparison of the methods are in [RESULTS.md](RESULTS.md).

## Running the scripts

```bash
python3 -m venv .venv
.venv/bin/pip install numpy matplotlib
.venv/bin/python Nelder_Mead.py
```

The Pyomo notebooks also need `pyomo`, `pandas`, `openpyxl` and a suitable solver.

## License

[MIT](LICENSE), Copyright (c) 2023 AlirezaEnergy
