# Reproduce the finite checks

[Project overview](../README.md) · [Python checks](verify.py) · [Dependencies](requirements.txt)

Use Python 3.10 or newer and run these commands at the repository root.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The program generates all inputs, runs every check and exits with an error on failure. The reported values below were obtained with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Small differences in the last digits are expected.

## A finite example

At frequency B = 64 and efficiency 1/2, the regularized square-wave score with cutoff rate one is about 0.242318. Allowing total variation error 0.05 in one gap lowers the guaranteed score by 0.10. Inserting the remaining score into the slope bound gives a numerical lower bound of about **7.21 nats per click** for classical models whose states are even under time reversal.

The same example also distinguishes two equilibrium simulations near the error threshold.

| Quantity | Approximate value |
| --- | ---: |
| Limiting error threshold | 0.212207 |
| Gap error of a single exponential | 0.212218 |
| Gap error of the two-rate mixture | 0.211773 |

At each click the mixture draws a new rate. It selects the fast rate 2B with probability equal to the efficiency divided by 8B. Otherwise it selects the efficiency as its rate. The check verifies detailed balance of this generator and the distribution of the component immediately after a click.

## What each check tests

- **Quantum dynamics.** Build the conditional generator on four matrix units, retaining the recycling term for missed clicks. Compare the density from matrix exponentials with the three residues of the gap transform. Integrating via the inverse generator checks the mass, mean and second moment.
- **Score.** Integrate each scalar exponential against the alternating signs of the cosine. Independently evolve the conditional density matrix over four quarter periods and sum the matrix geometric series.
- **Directed marks.** In a three-state example, forward jumps click and reverse jumps remain silent. Two states also have self clicks. Check the derivative against the forward and reversed conditional transforms. The entropy calculation uses the full state transition rates.
- **Reversal convention.** A six-state model exchanges its two layers under reversal. Check stationarity, parity-reversed fluxes for both types of transition, and equality of the two gap densities at four times.
- **Exact rings.** Use efficiencies 1/4, 1/2 and 4/5 at frequencies 32, 64 and 128. Check rate positivity, the eigenvector equations, row sums, reset mass and stationary occupations. Compare the sparse ring transform with the four-dimensional quantum resolvent at five complex arguments. The output reports the smallest click rate, the entropy per click S divided by B squared and the largest transform discrepancy.
- **Entropy accounting.** Sum the product-form reset flows analytically, then replace each neighboring pair's contribution by the cost of its combined reset and silent flows. Check the resulting cost against the cost with channels kept separate. For the smallest ring, also form the full transition matrix and sum over all unordered pairs.
- **Threshold.** Compute half the integrated absolute difference of densities at two mesh sizes, adding panel boundaries near sign changes. The comparison includes both perfect and imperfect detection.

## Rare detections

The same command checks the [discounted inequality](../science/rare-clicks.md) for a three-state chain with directional marks and self-clicks. It varies the marked rates by factors 1, 0.01 and 0.00001. Both orientations of the weighted gradient estimate are checked at three complex arguments, with the fractional exponent used for interpolation and at exponent two.

It then builds the [exact simulator](../science/rare-simulator.md) at frequencies 24, 64 and 128 for inverse powers one, two and three. It checks positivity, normalization, occupation, the mean and the transform at arguments 0, 1, 1 + iB and 2 + 3iB. The reference comes directly from the four quantum matrix units. The maximum relative discrepancy must stay below 2e-7. At frequency 24 the entropy sum over the full matrix independently checks the sparse decomposition on all three examples.

| Frequency | Cost at 1/B | Cost at 1/B² | Cost at 1/B³ |
| --- | ---: | ---: | ---: |
| 24 | 1510.918 | 68.006 | 2.844 |
| 64 | 4212.991 | 67.857 | 1.061 |
| 128 | 8548.684 | 67.823 | 0.530 |

These are nats per click for the constructed model. They illustrate the three scaling regimes. The coefficient of the optimal cost remains undetermined.

## Precision and limits

The default absolute tolerance is 2e-10 with no relative tolerance. Ring transforms and local eigenvector equations use 1e-8. Checks affected by cancellation of large rates or accumulated occupation errors allow 1e-7. The program uses positive rates and weights throughout the exact ring tests.

The total variation calculation uses 12-point Gauss–Legendre quadrature with at least 24 and 48 panels per period. An exponential envelope bounds the discarded tail by 1e-11. The two estimates must agree within 5e-8, and the mixture must clear the threshold by more than twenty times the sum of the mesh discrepancy and tail bound. The mesh discrepancy is an empirical stability test.

These are floating-point checks at selected parameters. The proofs establish the large-frequency conclusions. The finite lower bound does not estimate the optimal prefactor, and the examples make no inference about the power used by an actual detector.

## clock-bins

[Proof](../science/clock-bins.md) · [Script](check_clock_bins.py)

Detection efficiency one half. Each waiting time is rounded independently after a reset. The pole polynomial comes from the exact qubit transform. Evaluate the three residues, integrate each exponential over each bin, then sum absolute mass differences from a rate-eta exponential. At B=3000, 0.001 allows a few inverse-frequency corrections. Normalization and positivity separately bound numerical concerns. This is a finite benchmark.

Run with Python 3.11 or later and NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_clock_bins.py
```

Expected output follows.

```text
bin phase 3.141593 distance 3.242e-05 limit 0.0
bin phase 2.094395 distance 0.18377628 limit 0.1837763
bin phase 1.570796 distance 0.21220658 limit 0.21220659
bin phase 4.442883 distance 0.0760097 limit 0.07600981
```

Tests one finite B and four phases, excluding the threshold equality assertion. The classical lower bound uses the analytic transform argument.
