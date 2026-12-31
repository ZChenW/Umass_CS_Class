"""COMPSCI 590OP PA7. Linear and Probit regression by Gibbs sampling."""

import os
import timeit
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/pa7-matplotlib")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import expit
from scipy.stats import invwishart, norm, truncnorm

STEPS, BURN = 1000, 500
SELECTED = [0, 7, 8]


def template_data():
    """Data generation from the Dec 14 Colab, Code skeleton PA7-MCMC."""
    np.random.seed(0)
    N, P = 100, 10
    X = np.random.normal(size=(N, P))
    beta = np.random.normal(size=P)
    y = np.dot(X, beta) + np.random.normal(size=N)
    return X, y, beta


def linreg_ols(X, y):
    betahat = np.linalg.inv(X.T @ X) @ (X.T @ y)
    sig2hat = np.sum((y - X @ betahat)**2) / len(y)
    return betahat, sig2hat


def linreg_B(X, y, T, *, return_chain=False):
    """Gibbs sampling with independent normal and inverse-gamma priors."""
    N, P = X.shape
    mu_beta = np.zeros(P)
    Sig_beta = np.eye(P)
    Pres_beta = np.linalg.inv(Sig_beta)
    alpha_beta = beta_beta = 1.0
    # Index zero holds the OLS start, followed by T actual draws.
    beta = np.zeros((P, T+1))
    sig2 = np.zeros(T+1)
    beta[:, 0], sig2[0] = linreg_ols(X, y)
    XtX, Xty = X.T @ X, X.T @ y
    for t in range(1, T+1):
        V = np.linalg.inv(Pres_beta + XtX / sig2[t-1])
        m = V @ (Pres_beta @ mu_beta + Xty / sig2[t-1])
        beta[:, t] = np.random.multivariate_normal(m, V)
        r = y - X @ beta[:, t]
        rate = beta_beta + 0.5 * (r @ r)
        sig2[t] = 1 / np.random.gamma(alpha_beta + N/2, scale=1/rate)
    start = T//2 + 1
    betaout = beta[:, start:].mean(axis=1)
    sig2out = sig2[start:].mean()
    if return_chain:
        return betaout, sig2out, beta[:, 1:].T, sig2[1:]
    return betaout, sig2out


def probit_data(X, response):
    """Use the continuous response as latent z, then hide features independently."""
    Xin = X.copy()
    Xin[np.random.default_rng(42).random(X.shape) < 0.25] = np.nan
    return Xin, (response > 0).astype(int)


def mean_fill(Xin):
    X = np.asarray(Xin, dtype=float)
    if np.any(np.isnan(X).all(axis=0)):
        raise ValueError("Each column needs at least one observed value.")
    return np.where(np.isnan(X), np.nanmean(X, axis=0), X)


def logreg_misx(Xin, y):
    """Fit unpenalized logistic regression using PA1's backtracking GD."""
    X = mean_fill(Xin)
    y = np.asarray(y, dtype=float).ravel()

    def loss(b):
        return np.logaddexp(0, (1 - 2*y) * (X @ b)).sum()

    beta = np.zeros(X.shape[1])
    value = loss(beta)
    for _ in range(10000):
        g = X.T @ (expit(X @ beta) - y)
        step = 1.0
        while loss(beta - step*g) > value - 0.5 * step * (g @ g):
            step *= 0.5
        beta -= step*g
        new_value = loss(beta)
        if abs(value - new_value) <= 1e-15 * value:
            return beta
        value = new_value
    raise RuntimeError("Gradient descent reached the iteration limit.")


def truncrandn(mu, sigma, indic, rng=None):
    """Truncate N(mu, sigma) at zero. Here sigma is a variance."""
    sd = np.sqrt(sigma)
    cut = -np.asarray(mu) / sd
    lo = np.where(indic, cut, -np.inf)
    hi = np.where(indic, np.inf, cut)
    return truncnorm.rvs(lo, hi, loc=mu, scale=sd, random_state=rng)


def draw_normal(Q, h, rng):
    """Draw N(Q^{-1} h, Q^{-1}) for one or more rows of h."""
    L = np.linalg.cholesky(Q)
    a = np.linalg.solve(L, h.T)
    return np.linalg.solve(L.T, a + rng.standard_normal(a.shape)).T


def missing_groups(Xin):
    """Rows with the same missing columns share one conditional precision."""
    masks, labels = np.unique(np.isnan(Xin), axis=0, return_inverse=True)
    groups = []
    for k, mask in enumerate(masks):
        if mask.any():
            groups.append((np.flatnonzero(labels == k), np.flatnonzero(mask),
                           np.flatnonzero(~mask)))
    return groups


def impute(X, groups, z, beta, mu, cov, rng):
    """Update only the missing block of each row, conditional on z and X_obs."""
    P = np.linalg.solve(cov, np.eye(len(beta)))
    Q = P + np.outer(beta, beta)
    h = P @ mu + z[:, None] * beta
    for rows, m, o in groups:
        rhs = h[np.ix_(rows, m)] - X[np.ix_(rows, o)] @ Q[np.ix_(o, m)]
        X[np.ix_(rows, m)] = draw_normal(Q[np.ix_(m, m)], rhs, rng)


def draw_feature_params(X, rng):
    """Normal-inverse-Wishart prior (0, 1, d+2, I)."""
    n, d = X.shape
    avg = X.mean(axis=0)
    centered = X - avg
    scale = np.eye(d) + centered.T @ centered + n/(n+1) * np.outer(avg, avg)
    cov = invwishart.rvs(df=d+2+n, scale=scale, random_state=rng)
    cov = np.atleast_2d(cov)
    mu = rng.multivariate_normal(n/(n+1) * avg, cov/(n+1))
    return mu, cov


def gibbs(Xin, y, steps=STEPS, seed=7):
    rng = np.random.default_rng(seed)
    X = mean_fill(Xin)
    y = np.asarray(y).ravel()
    groups = missing_groups(Xin)
    d = X.shape[1]
    mu, cov = np.zeros(d), np.eye(d)
    beta = np.zeros(d)
    draws = np.empty((steps, d))
    z_draws = np.empty((steps, len(y)))
    missing = np.isnan(Xin)
    x_draws = np.empty((steps, missing.sum()))
    for t in range(steps):
        z = truncrandn(X @ beta, 1., y, rng)
        # N(0, I) prior for beta, unit latent noise variance.
        beta = draw_normal(np.eye(d) + X.T @ X, X.T @ z, rng)
        impute(X, groups, z, beta, mu, cov, rng)
        mu, cov = draw_feature_params(X, rng)
        draws[t], z_draws[t], x_draws[t] = beta, z, X[missing]
    return draws, z_draws, x_draws


def diagnostics(kept):
    """Two half-chain means and a batch-means Monte Carlo standard error."""
    halves = np.array_split(kept, 2)
    means = np.array([a.mean(axis=0) for a in halves])
    batches = kept.reshape(20, -1, kept.shape[1]).mean(axis=1)
    mcse = batches.std(axis=0, ddof=1) / np.sqrt(len(batches))
    sd = kept.std(axis=0, ddof=1)
    lo, hi = np.quantile(kept, [0.025, 0.975], axis=0)
    lag1 = [np.corrcoef(a[:-1], a[1:])[0, 1] for a in kept.T]
    return np.column_stack((means.T, sd, lag1, mcse, lo, hi))


def trace(ax, series):
    t = np.arange(1, len(series)+1)
    ax.axvspan(1, BURN, color="#eef0f3")
    ax.plot(t[:BURN], series[:BURN], lw=0.65, color="#778090", label="Burn-in")
    ax.plot(t[BURN:], series[BURN:], lw=0.65, color="#1555a2", label="Retained")
    ax.axvline(BURN, lw=0.8, color="#343e49")
    ax.set(xticks=[1, 250, 500, 750, 1000], xlim=(1, len(series)))


def plot_latents(out, z, x, Xin):
    i, j = np.argwhere(np.isnan(Xin))[0]
    fig, ax = plt.subplots(1, 2, figsize=(8.6, 1.55), layout="constrained")
    trace(ax[0], z[:, i])
    trace(ax[1], x[:, 0])
    ax[0].set(ylabel=rf"$z_{{{i+1}}}$", xlabel="Iteration")
    ax[1].set(ylabel=rf"$x_{{{i+1},{j+1}}}$", xlabel="Iteration")
    fig.savefig(out / "latent.pdf")
    plt.close(fig)


def plot_coefficients(path, draws, truth):
    fig, axes = plt.subplots(3, 2, figsize=(8.6, 5.2),
                             width_ratios=[1.2, 1], layout="constrained")
    for (left, right), j in zip(axes, SELECTED):
        trace(left, draws[:, j])
        left.set_ylabel(rf"$\beta_{{{j+1}}}$", fontsize=12)
        sample = draws[BURN:, j]
        # Keep both the prior mode and the full histogram in view.
        lo = min(sample.min(), truth[j], 0) - 0.2
        hi = max(sample.max(), truth[j], 0) + 0.2
        grid = np.linspace(lo, hi, 300)
        right.hist(sample, bins=20, density=True, color="#339692",
                   edgecolor="white", linewidth=0.45, label="Posterior")
        right.plot(grid, norm.pdf(grid), color="#363953", lw=1.6, label="Prior")
        right.axvline(truth[j], color="#ce4d16", ls="--", lw=1.6, label="Truth")
        right.set(xlim=(lo, hi), ylabel="Density")
    for ax in axes[0]:
        ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
                  frameon=False, handlelength=1.6, columnspacing=1.1)
    axes[-1, 0].set_xlabel("Iteration")
    axes[-1, 1].set_xlabel("Coefficient value")
    fig.savefig(path)
    plt.close(fig)


def write_estimates(path, truth, baseline, posterior):
    # The left and right halves show coefficients 1-5 and 6-10.
    def row(j):
        return (rf"$\beta_{{{j+1}}}$ & " +
                " & ".join(f"${v[j]:.4f}$"
                           for v in (truth, baseline, posterior)))
    with path.open("w") as f:
        for j in range(5):
            print(row(j), "&", row(j+5), r"\\", file=f)


def main():
    out = Path(__file__).resolve().parent / "results"
    out.mkdir(exist_ok=True)
    X, response, truth = template_data()
    start = timeit.default_timer()
    ols, residual_var = linreg_ols(X, response)
    ols_ms = 1000 * (timeit.default_timer() - start)
    start = timeit.default_timer()
    bayes, var, linear, sig2 = linreg_B(X, response, STEPS, return_chain=True)
    bayes_ms = 1000 * (timeit.default_timer() - start)
    print("Linear regression. Time (ms):", ols_ms, bayes_ms)
    print("Variance estimates:", residual_var, var)
    print("Linear diagnostics:", diagnostics(linear[BURN:])[SELECTED])
    np.savez_compressed(out / "linear.npz", X=X, response=response, truth=truth,
                        ols=ols, residual_var=residual_var, beta=linear, sig2=sig2)
    write_estimates(out / "linear.tex", truth, ols, bayes)

    Xin, y = probit_data(X, response)
    base = logreg_misx(Xin, y)
    draws, z, x = gibbs(Xin, y)
    estimate = draws[BURN:].mean(axis=0)
    stats = diagnostics(draws[BURN:])
    np.savez_compressed(out / "chain.npz", Xin=Xin, y=y, truth=truth,
                        baseline=base, beta=draws, z=z, x_missing=x)
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "pdf.fonttype": 42})
    plot_latents(out, z, x, Xin)
    plot_coefficients(out / "linear.pdf", linear, truth)
    plot_coefficients(out / "coefficients.pdf", draws, truth)
    write_estimates(out / "estimates.tex", truth, base, estimate)
    print("X shape:", Xin.shape, "Missing:", np.isnan(Xin).sum(), "Ones:", y.sum())
    print("Ground truth:", truth)
    with (out / "numbers.tex").open("w") as f:
        for name, b in [("OLS", ols), ("Bayes", bayes),
                        ("Logistic", base), ("Probit", estimate)]:
            err = np.linalg.norm(b - truth)
            print(name, b, "L2 error:", err)
            print(rf"\newcommand{{\{name}Error}}{{{err:.4f}}}", file=f)
        for name, v in [("OLSTime", ols_ms), ("BayesTime", bayes_ms),
                        ("OLSVar", residual_var), ("BayesVar", var)]:
            print(rf"\newcommand{{\{name}}}{{{v:.4f}}}", file=f)
    print("j  half1  half2  sd  lag1  mcse  q025  q975")
    with (out / "diagnostics.tex").open("w") as f:
        for j in SELECTED:
            print(j+1, stats[j])
            values = " & ".join(f"{v:.3f}" for v in stats[j, :5])
            lo, hi = stats[j, -2:]
            print(rf"$\beta_{{{j+1}}}$ & {values} & $[{lo:.4f}, {hi:.4f}]$ \\",
                  file=f)


if __name__ == "__main__":
    main()
