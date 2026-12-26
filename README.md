# grid-convergence

Estimate an asymptotic value from results on at least three uniformly refined grids. The analysis sorts spacings from coarse to fine, checks that adjacent refinement ratios agree, estimates observed order when the first differences are monotone, and applies Richardson extrapolation.

## Example

```python
from grid_convergence import analyze

result = analyze(
    [1.0, 0.5, 0.25, 0.125],
    [2.25, 2.0625, 2.015625, 2.00390625],
)
print(result["observed_order"], result["extrapolated_limit"])
```

Run `python -m unittest -v test_grid_convergence.py` from the repository root.

The estimate assumes a regular asymptotic error regime and a uniform refinement ratio. Oscillatory or non-asymptotic errors, mixed discretization effects, and uncertain input data can make extrapolation misleading. This is a numerical aid, not a substitute for a convergence study or an error bound.

AI assistance contributed to parts of the implementation and documentation. Check the assumptions against the solver and data you are studying. See [LICENSE](LICENSE).
