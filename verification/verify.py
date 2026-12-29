"""Deterministic finite checks for Classical Cost of Quantum Clicks."""
from math import ceil, pi

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm
from scipy.sparse import block_diag, coo_matrix, eye
from scipy.sparse.linalg import spsolve


def require(test, message):
    if not test:
        raise AssertionError(message)


def close(actual, expected, atol=2e-10):
    assert_allclose(actual, expected, rtol=0, atol=atol, equal_nan=False)


def no_click(B, eta):
    """Build the conditional generator directly on the four matrix units."""
    H = np.hypot(B, 1) * np.array([[0, 1], [1, 0]]) / 2
    L = np.diag([np.sqrt(2), 0])
    R = L.conj().T @ L

    def evolve(x):
        jump = L @ x @ L.conj().T
        return (-1j * (H @ x - x @ H) - (R @ x + x @ R) / 2
                + (1 - eta) * jump)

    units = np.eye(4).reshape(4, 2, 2)
    A = np.column_stack([evolve(x).ravel() for x in units])
    return A, units[0].ravel(), eta * R.T.ravel()


def polynomials(B, eta):
    K = 1 + B**2
    return np.poly1d([2*eta, 2*eta, K*eta]), np.poly1d([1, 1+2*eta, K+2*eta, K*eta])


def modes(B, eta):
    """Read the three decays and amplitudes from the scalar rational law."""
    num, den = polynomials(B, eta)
    roots = den.r
    real = roots[np.argmin(abs(roots.imag))]
    pair = roots[np.argmax(roots.imag)]
    close(real.imag, 0)
    require(pair.imag > 0 and max(roots.real) < 0, "expected damped pair")
    derivative = den.deriv()
    C = (num(real) / derivative(real)).real
    return -real.real, -pair.real, pair.imag, C, 2*num(pair)/(C*derivative(pair))


def density(t, params):
    a, b, omega, C, z0 = params
    return C * (np.exp(-a*t) + (z0*np.exp((-b + 1j*omega)*t)).real)


def quantum_checks():
    for B in [1.5, 9, 64]:
        for eta in [0.25, 0.5, 1]:
            A, start, rate = no_click(B, eta)
            params = modes(B, eta)
            for t in [0, 0.03, 0.5, 1.1, 3.7]:
                physical = rate @ expm(t*A) @ start
                close(physical, density(t, params))
                if eta == 1:
                    ideal = 2*np.exp(-t)*(np.cos(B*t/2)-np.sin(B*t/2)/B)**2
                    close(physical, ideal)
            dwell = np.linalg.inv(-A)
            mean = rate @ dwell @ dwell @ start
            second = 2 * rate @ dwell @ dwell @ dwell @ start
            close(rate @ dwell @ start, 1)
            close(mean, 1/eta)
            close(second/mean**2 - 1, 1 + 2*eta/(B**2 + 1))
    print("Qubit density, mass and first two moments passed")


def square_score(B, eta, cutoff_rate=1.0):
    """Integrate the regularized sign of cos(B t) by half periods."""
    a, b, omega, C, z0 = modes(B, eta)

    def integral(s):
        u = np.exp(-s*pi/(2*B))
        return (1 - 2*u/(1+u**2))/s

    def weighted(s):
        return integral(s) - integral(s+cutoff_rate)

    return C*(weighted(a) + (z0*weighted(b - 1j*omega)).real)


def witness_check():
    # Compare with evolution of the physical no-click state over one period.
    B, eta, cutoff_rate, error = 64, 0.5, 1, 0.05
    A, start, rate = no_click(B, eta)

    def integral_matrix(u):
        K = A - u*np.eye(4)
        step = expm(K*pi/(2*B))
        # Quarter-period signs are +, -, -, +.
        total = np.linalg.solve(K, step-np.eye(4))
        one = total @ (np.eye(4)-step-step@step+step@step@step)
        return rate @ one @ np.linalg.solve(np.eye(4)-np.linalg.matrix_power(step, 4), start)

    value = square_score(B, eta, cutoff_rate)
    close(value, integral_matrix(0) - integral_matrix(cutoff_rate))
    bound = max(0., (abs(value)-2*error)*2*B/(pi*cutoff_rate)-2)**2/2
    require(bound > 0, "expected a positive finite witness")
    print(f"At B=64, eta=0.5, TV<=0.05   score={value:.7f}   cost lower bound={bound:.6f}")


def stationary(Q):
    system = Q.T.copy()
    system[-1] = 1
    prob = np.linalg.solve(system, np.eye(len(Q))[-1])
    close(prob @ Q, 0)
    require(min(prob) > 0, "nonpositive stationary weights")
    return prob


def pair_cost(a, b):
    return (a - b) * np.log(a / b)


def aggregate_cost(flow):
    """Undirected edge sum on an already aggregated stationary flow per click."""
    i, j = np.triu_indices(len(flow), k=1)
    return pair_cost(flow[i, j], flow[j, i]).sum()


def directed_checks():
    # Each forward transition is marked, its reverse is silent. Include self clicks.
    Q = np.array([[-8., 7, 1], [2, -7, 5], [9, 1, -10]])
    M = np.array([[.2, 7, 0], [0, 0, 5], [9, 0, 1.1]])
    P = stationary(Q)
    nu = P @ M.sum(axis=1)
    S = aggregate_cost(P[:, None] * Q / nu)
    T = Q - M

    def adj(A):
        return A.T * P[None, :] / P[:, None]

    start = P @ M / nu
    largest = 0.
    for s in (0.01j, 0.3+0.7j, 5j, 3+9j, 20j):
        R = np.linalg.inv(s*np.eye(3) - T)
        h = R @ M.sum(axis=1)
        g = np.linalg.solve(s.conjugate()*np.eye(3) - adj(T), adj(M).sum(axis=1))
        require(max(abs(h).max(), abs(g).max()) <= 1+1e-12, "transform modulus")
        derivative = -start @ R @ h
        close(derivative, -np.vdot(g, P*h)/nu)
        slope = abs(s.imag * derivative)
        require(slope <= 2+np.sqrt(2*S)+1e-12, "gap slope bound")
        largest = max(largest, slope)
    print(f"Directed marks and self clicks passed   S={S:.6f}   max slope={largest:.6f}")


def parity_check():
    """Double a renewal chain and reverse its layer at each marked event."""
    T = np.array([[-6., 4, 1], [1, -7, 4], [3, 1, -9]])
    r = -T.sum(axis=1)
    alpha = np.array([.2, .5, .3])
    P = stationary(T + np.outer(r, alpha))
    nu = P @ r
    ell = nu*alpha/P
    reverse = T.T * P[None, :] / P[:, None]
    z = np.zeros_like(T)
    silent = np.block([[T, z], [z, reverse]])
    marks = np.block([[z, np.outer(r, P*r/nu)], [np.outer(ell, alpha), z]])
    flip = np.array([3, 4, 5, 0, 1, 2])
    weights = np.tile(P/2, 2)
    close((silent + marks).sum(axis=1), 0)
    close(weights @ (silent + marks), 0)
    for block in [silent, marks]:
        flux = weights[:, None]*block
        close(flux, flux.T[np.ix_(flip, flip)])
    for t in [0., .1, .8, 3.]:
        close(alpha @ expm(t*T) @ r, (P*r/nu) @ expm(t*reverse) @ ell)
    print("Layer exchange under time reversal passed")


def ring_block(B, a, b, omega, C, z0):
    """Build the positive ring, allowing subnormalized initial weight."""
    d = b-a
    N = 2*ceil(2*pi*omega/d)
    j = np.arange(N)
    angle = 2*pi*j/N
    w = np.full(N, 1/(B**2*N))
    w[0] += 1-1/B**2
    u = np.exp(1j*angle + d*(np.cos(angle)-1)/(4*omega))
    z = z0*u/(w @ u)
    # Nearest-neighbor rates solve two real equations at each vertex.
    plus = np.roll(z, -1)-z
    minus = np.roll(z, 1)-z
    target = (-d+1j*omega)*z
    det = (plus.conj()*minus).imag
    p = (target.conj()*minus).imag / det
    q = (plus.conj()*target).imag / det
    close(p*plus + q*minus, target, 1e-8)
    H = 1/a + (z/(b-1j*omega)).real
    alpha = C*w*H
    r = (1+z.real)/H
    require(min(x.min() for x in (p, q, H, alpha, r)) > 0, "ring positivity")
    forward = p*np.roll(H, -1)/H
    backward = q*np.roll(H, 1)/H
    rows = np.tile(j, 3)
    cols = np.r_[(j+1) % N, (j-1) % N, j]
    T = coo_matrix((np.r_[forward, backward, -p-q-a], (rows, cols)),
                   shape=(N, N)).tocsc()
    close(T @ np.ones(N), -r, 1e-7)
    return T, alpha, r, forward, backward


def ring_check(B, eta):
    T, alpha, r, forward, backward = ring_block(B, *modes(B, eta))
    N = len(r)
    close(alpha.sum(), 1)
    # Occupations integrate the silent process up to the next mark.
    mu = spsolve(-T.T, alpha)
    require(mu.min() > 0, "nonpositive expected occupations")
    close(mu.sum(), 1/eta, 1e-7)
    close(mu @ r, 1, 1e-7)
    close(mu @ T + (mu @ r)*alpha, 0, 1e-7)

    # Merge reset and silent flows on shared edges before charging entropy.
    v = mu*r
    f, g = mu*forward, np.roll(mu*backward, -1)
    x, y = v*np.roll(alpha, -1), np.roll(v, -1)*alpha
    log_ratio = np.log(v/alpha)
    reset = (v*alpha.sum() - alpha*v.sum()) @ log_ratio
    S = reset + (pair_cost(f+x, g+y) - pair_cost(x, y)).sum()
    separated = reset + pair_cost(f, g).sum()
    require(0 < S <= separated + 1e-7, "log-sum check")
    if N < 1200:
        flow = mu[:, None]*(T.toarray() + np.outer(r, alpha))
        close(aggregate_cost(flow), S, 1e-7)

    A, start, rate = no_click(B, eta)
    errors = []
    for s in [0, 1, 1j*B, 1j*(B+1), 1+2j*B]:
        R = np.linalg.inv(s*np.eye(4) - A)
        physical = rate @ R @ start
        model = alpha @ spsolve(s*eye(N, format="csc") - T, r)
        errors.append(abs(physical-model))
        slope = abs(s.imag * (rate @ R @ R @ start))
        require(slope <= 2+np.sqrt(2*S)+1e-7, "ring slope bound")
    require(max(errors) < 1e-8, "qubit and ring transforms disagree")
    require(abs(square_score(B, eta)) <= pi*(2+np.sqrt(2*S))/(2*B)+1e-8,
            "regularized square-wave inequality")
    print(f"{B:3}   {eta:4.2f}   {N:6}   {min(r):.3e}   {S/B**2:9.5f}   {max(errors):.2e}")


def boundary_check(B, eta):
    params = modes(B, eta)
    a, b, _, C, z0 = params
    weight = eta/(8*B)
    rates = np.array([eta, 2*B])
    weights = np.array([1-weight, weight])
    redraw = np.outer(rates, weights)
    P = stationary(redraw - np.diag(rates))
    flow = P[:, None] * redraw
    close(flow, flow.T)
    close(flow.sum(axis=0)/flow.sum(), weights)

    end = 30/min(a, b, eta)
    tail = (C*(np.exp(-a*end)/a + abs(z0)*np.exp(-b*end)/b)
            + np.exp(-eta*end))/2
    require(tail < 1e-11, "truncated TV tail")
    nodes, weights_g = np.polynomial.legendre.leggauss(12)

    def difference(t, fast_weight):
        base = eta*np.exp(-eta*t)
        fast = 2*B*np.exp(-2*B*t)
        return density(t, params) - ((1-fast_weight)*base + fast_weight*fast)

    def integrate(panels_per_period, fast_weight):
        panels = ceil(end*B*panels_per_period/(2*pi))
        edges = np.linspace(0, end, panels+1)
        f = difference(edges, fast_weight)
        # A change of sign creates a corner after taking the absolute value.
        # Place an extra panel boundary at a secant estimate of each crossing.
        k, = np.where(f[1:]*f[:-1] < 0)
        h = edges[k+1] - edges[k]
        crossing = edges[k] + h*f[k]/(f[k]-f[k+1])
        split = np.sort(np.r_[edges, crossing])
        half = np.diff(split)/2
        t = split[:-1, None] + half[:, None]*(1+nodes)
        integral = half @ (np.abs(difference(t, fast_weight)) @ weights_g)
        return integral/2

    coarse = np.array([integrate(24, x) for x in [0, weight]])
    fine = np.array([integrate(48, x) for x in [0, weight]])
    discrepancy = np.max(abs(coarse-fine))
    cutoff = 2*eta/(pi*(1+eta))
    require(discrepancy < 5e-8, "unstable quadrature")
    require(cutoff-fine[1] > 20*(discrepancy+tail), "boundary margin")
    print(f"{B:3}   {eta:4.2f}   {cutoff:.7f}   {fine[0]:.7f}   "
          f"{fine[1]:.7f}   {discrepancy:.2e}")


def discounted_check():
    """Test the two weighted bounds against a directional marked chain."""
    Q = np.array([[-8., 7, 1], [2, -7, 5], [9, 1, -10]])
    pi0 = stationary(Q)

    def adj(X):
        return X.T*pi0[None, :]/pi0[:, None]

    for scale in (1., 1e-2, 1e-5):
        M = scale*np.array([[.2, 7, 0], [0, 0, 5], [9, 0, 1.1]])
        T, r = Q-M, M.sum(axis=1)
        nu = pi0 @ r
        alpha = pi0 @ M / nu
        S = aggregate_cost(pi0[:, None]*Q/nu)
        for m, w in ((.1, 2.), (1., 32.), (3., 80.)):
            s = m+1j*w
            D = np.eye(3)
            H = np.linalg.solve(m*D-T, r)
            K = np.linalg.solve(m*D-adj(T), adj(M).sum(axis=1))
            h = np.linalg.solve(s*D-T, r)
            k = np.linalg.solve(s.conjugate()*D-adj(T), adj(M).sum(axis=1))
            R = alpha @ H
            close(K @ (pi0*r), nu*R)
            delta = 1/np.log(np.e/R)
            flow = pi0[:, None]*Q
            for A, v, X, Y in ((flow, h, H, K), (flow.T, k, K, H)):
                jump = abs(v[:, None]-v)**2
                for power in (delta, 1.):
                    energy = (A*Y[:, None]*jump/(X[:, None]+X)**(1-power)).sum()
                    require(power*energy <= 4*nu*R*(1+1e-10), "weighted energy")
            slope = w*abs(alpha @ np.linalg.solve(s*D-T, h))
            bound = 2*R+4*np.e*R/delta+2*np.sqrt(S*R)
            require(slope <= bound, "discounted derivative")
    print("Discounted forward and reverse energy checks passed")


def rare_check(B, exponent):
    eta = B**(-exponent)
    a, b, omega, C, z0 = modes(B, eta)
    gamma = 0.25
    Cf = C*(1-0.001/B)
    Tf, af, rf, forward, backward = ring_block(B, gamma, b, omega, Cf, C*z0/Cf)
    mass, value = C/a-Cf/gamma, C-Cf
    aD = value/(2*a)
    aA = mass-aD
    rA = value/(2*aA)
    Ts = np.array([[-gamma, gamma-rA], [0., -a]])
    T = block_diag((Ts, Tf), format="csc")
    r, alpha = np.r_[rA, a, rf], np.r_[aA, aD, af]
    N = len(alpha)
    require(min(r.min(), alpha.min(), gamma-rA) > 0, "rare simulator positivity")
    close(alpha.sum(), 1)
    close(T @ np.ones(N), -r, 1e-7)
    mu = spsolve(-T.T.tocsc(), alpha)
    require(mu.min() > 0, "rare occupation positivity")
    close(mu @ r, 1, 1e-7)
    close(eta*mu.sum(), 1, 1e-7)
    close(mu @ T + (mu @ r)*alpha, 0, 1e-7)
    # Sum all reset flows first, then combine them with the silent edges.
    v = mu*r
    S = (v*alpha.sum()-alpha*v.sum()) @ np.log(v/alpha)
    x, y = v[0]*aD, v[1]*aA
    S += pair_cost(x+mu[0]*(gamma-rA), y)-pair_cost(x, y)
    x = v[2:]*np.roll(af, -1)
    y = np.roll(v[2:], -1)*af
    f = mu[2:]*forward
    g = np.roll(mu[2:]*backward, -1)
    S += (pair_cost(f+x, g+y)-pair_cost(x, y)).sum()
    require(S > 0, "positive total cost")
    if N < 1400:
        flow = mu[:, None]*(T.toarray()+np.outer(r, alpha))
        close(aggregate_cost(flow), S, 1e-7)

    # The reference starts from the physical generator on four matrix units.
    A, start, rate = no_click(B, eta)
    errors = []
    for s in (0., 1., 1+1j*B, 2+3j*B):
        physical = rate @ np.linalg.solve(s*np.eye(4)-A, start)
        model = alpha @ spsolve(s*eye(N, format="csc")-T, r)
        errors.append(abs(model/physical-1))
    require(max(errors) < 2e-7, "relative error in rare transform")
    print(f"{B:3}   {exponent:3}   {N:5}   {S:10.5f}   {S/(eta*B**2):9.5f}   {max(errors):.2e}")


if __name__ == "__main__":
    quantum_checks()
    witness_check()
    directed_checks()
    parity_check()
    print("\n  B    eta        N   min exit     S/B^2      max transform error")
    for efficiency in [.25, .5, .8]:
        for frequency in [32, 64, 128]:
            ring_check(frequency, efficiency)
    print("\n  B    eta    cutoff      baseline    mixture     mesh difference")
    for efficiency in [.5, 1.]:
        for frequency in [64, 128]:
            boundary_check(frequency, efficiency)
    discounted_check()
    print("\n  B     exp       N            S   S/(eta B^2)   relative error")
    for frequency in (24, 64, 128):
        for exponent in (1, 2, 3):
            rare_check(frequency, exponent)
    print("\nAll finite checks passed.")
