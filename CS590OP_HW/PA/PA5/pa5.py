import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/pa5-matplotlib")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
MAXIT, TOL = 10000, 1e-15  # same as PA1
LAMS = (0, 0.1, 1, 10, 100)
NBLOCKS, BLOCK = 10, 100


# Step 1: D, D^T and D D^T without building the (N-1) x N difference matrix.
def D(x):
    # x is the input vector with length N; res[i] = x[i+1] - x[i], length N-1
    res = x[1:] - x[:-1]
    return res


def DT(y):
    # y is the input vector with length N-1; res[j] = y[j-1] - y[j] with
    # y[-1] = y[N-1] = 0, length N
    res = np.empty(len(y) + 1)
    res[0] = -y[0]
    res[1:-1] = y[:-1] - y[1:]
    res[-1] = y[-1]
    return res


def DDT(x):
    # x is the input vector with length N-1; D D^T is tridiagonal (-1, 2, -1)
    res = 2 * x
    res[:-1] -= x[1:]
    res[1:] -= x[:-1]
    return res


# Step 2: dual objective 0.5 ||y - D^T g||^2, its gradient D D^T g - D y,
# and the prox of the indicator of {||g||_inf <= lam}, i.e. projection onto the box.
f = lambda y, g, lam: 0.5 * np.sum((y - DT(g)) ** 2)
fp = lambda y, g: DDT(g) - D(y)
prox = lambda z, t, lam: np.clip(z, -lam, lam)
primal = lambda y, x, lam: 0.5 * np.sum((x - y) ** 2) + lam * np.abs(D(x)).sum()


def prox_gd(f, fp, prox, y, lam, x_init, ss, maxit, tol):
    # PA4's constant-step proximal gradient, without the matrix A
    x = np.array(x_init, dtype=float)
    values = [f(y, x, lam)]  # dual objective per iteration, kept for the Q2 convergence plot
    for k in range(1, maxit + 1):
        x = prox(x - ss * fp(y, x), ss, lam)
        values.append(f(y, x, lam))
        if abs(values[-1] - values[-2]) / max(abs(values[-2]), 1e-300) < tol:
            break
    return x, k, np.array(values)


def tv_denoise(y, lam, ss):
    g, k, values = prox_gd(f, fp, prox, y, lam, np.zeros(len(y) - 1), ss, MAXIT, TOL)
    return y - DT(g), g, k, values  # primal solution x* = y - D^T g*


def gap(y, g, lam):
    # primal objective at x = y - D^T g minus dual value 0.5||y||^2 - f(g); >= 0, = 0 at optimum
    return primal(y, y - DT(g), lam) - (0.5 * y @ y - f(y, g, lam))


def reference(y, lam, ss, maxit=10 ** 6):
    # Check only: accelerated prox-gradient (FISTA) with adaptive restart on the same
    # dual, run until the duality gap is below 1e-9, to get x* for every lambda.
    g = z = np.zeros(len(y) - 1)
    t = 1.0
    for k in range(1, maxit + 1):
        g_new = prox(z - ss * fp(y, z), ss, lam)
        if (z - g_new) @ (g_new - g) > 0:  # momentum points uphill: restart
            t, g_new = 1.0, prox(g - ss * fp(y, g), ss, lam)
        t_new = (1 + np.sqrt(1 + 4 * t * t)) / 2
        z = g_new + (t - 1) / t_new * (g_new - g)
        g, t = g_new, t_new
        if k % 500 == 0 and gap(y, g, lam) < 1e-9:
            break
    return y - DT(g), g, k


def main():
    out = ROOT / "results"
    out.mkdir(exist_ok=True)

    # Step 3: piecewise constant signal; each block is one N(0, 1) level plus
    # N(0, 0.01) noise (variance 0.01, so standard deviation 0.1) on every entry.
    np.random.seed(0)
    levels, y = [], []
    for _ in range(NBLOCKS):
        base = np.random.normal(0, 1)
        levels.append(base)
        y.append(base + np.random.normal(0, 0.1, BLOCK))
    y = np.concatenate(y)
    clean = np.repeat(levels, BLOCK)
    N = len(y)
    print(f"N = {N}, block levels = {np.round(levels, 3)}")
    print(f"||y - clean||_2 = {np.linalg.norm(y - clean):.3f}")

    # Check the operators against the explicit matrix once.
    Dm = np.diff(np.eye(N), axis=0)
    r = np.random.default_rng(1)
    u, v = r.normal(size=N), r.normal(size=N - 1)
    print("max operator error vs. explicit D:",
          max(np.abs(D(u) - Dm @ u).max(), np.abs(DT(v) - Dm.T @ v).max(),
              np.abs(DDT(v) - Dm @ Dm.T @ v).max()))

    # Q1: Gershgorin on the rows (-1, 2, -1) gives ||D D^T||_2 <= 4.
    L = 4.0
    ss = 1 / L
    exact = 2 - 2 * np.cos(np.pi * (N - 1) / N)
    smallest = 2 - 2 * np.cos(np.pi / N)
    print(f"L bound = {L:g}, step = {ss:g}; exact lambda_max(DD^T) = {exact:.6f}, "
          f"lambda_min = {smallest:.3e}, condition number = {exact / smallest:.3e}")
    lam_const = np.abs(np.cumsum(y - y.mean())[:-1]).max()
    print(f"x* is the constant mean(y) = {y.mean():.4f} iff lambda >= {lam_const:.3f}")

    # Q2: lambda sweep. Red: prox_gd with maxit/tol from PA1. Blue dashed: exact x*.
    fig, axes = plt.subplots(len(LAMS), 1, figsize=(7.2, 8.6), sharex=True, sharey=True,
                             layout="constrained")
    idx = np.arange(N)
    curves = {}
    for ax, lam in zip(axes, LAMS):
        x, g, k, values = tv_denoise(y, lam, ss)
        xs, gs, ks = reference(y, lam, ss)
        curves[lam] = values - f(y, gs, lam)
        err, err_s = np.linalg.norm(x - clean), np.linalg.norm(xs - clean)
        dxs = np.abs(D(xs))
        print(f"lam={lam:<4g} prox_gd: iters={k:5d}, gap={gap(y, g, lam):.2e}, "
              f"TV={np.abs(D(x)).sum():7.3f}, ||x-orig||={err:.3f}, "
              f"max|x-x*|={np.abs(x - xs).max():.4f}, clipped={np.count_nonzero(np.abs(g) >= lam) if lam else 0}")
        print(f"         exact x* ({ks} FISTA its): gap={gap(y, gs, lam):.1e}, TV={dxs.sum():7.3f}, "
              f"||x*-orig||={err_s:.3f}, jumps>1e-3: {np.count_nonzero(dxs > 1e-3)}, "
              f">0.05: {np.count_nonzero(dxs > 0.05)}")
        big = np.flatnonzero(dxs > 0.05)
        if len(big) < 20:
            print(f"         jumps after index {big}, levels {np.round(xs[np.r_[0, big + 1]], 3)}")
        ax.plot(idx, y, ".", color="0.65", ms=1.5, label="noisy $y$")
        ax.plot(idx, clean, color="k", lw=0.9, label="original (noiseless)")
        ax.plot(idx, x, color="C3", lw=1.1, label="denoised, prox_gd (maxit $10^4$)")
        ax.plot(idx, xs, "--", color="C0", lw=0.9, label=r"exact $x^\star$")
        ax.set_title(rf"$\lambda={lam:g}$: {k} iterations; error $\|x-x_{{\rm orig}}\|_2$ "
                     rf"= {err:.2f} (exact $x^\star$: {err_s:.2f})", fontsize=8)
        ax.tick_params(labelsize=7)
        for b in range(1, NBLOCKS):
            ax.axvline(b * BLOCK, color="0.9", lw=0.5, zorder=0)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside upper center", ncol=4,
               fontsize=7)
    axes[-1].set_xlabel("index $i$")
    fig.savefig(out / "denoise_lambda.pdf")
    plt.close(fig)
    print(f"noisy y block means: {np.round(y.reshape(NBLOCKS, BLOCK).mean(1), 3)}")

    # lambda = 100: no entry of g is ever clipped, so each step is x <- x - (1/4) D^T D x,
    # an explicit heat-equation step started from y.
    x_heat = y.copy()
    for _ in range(MAXIT):
        x_heat -= ss * DT(D(x_heat))
    x100, g100 = tv_denoise(y, 100, ss)[:2]
    print(f"lam=100: max|g| = {np.abs(g100).max():.2f} < 100, "
          f"max|prox_gd x - (I - D^T D/4)^10000 y| = {np.abs(x100 - x_heat).max():.1e}")

    fig, ax = plt.subplots(figsize=(3.6, 2.5), layout="constrained")
    for i, lam in enumerate(LAMS[1:]):
        c = curves[lam]
        ks = np.arange(len(c))
        keep = c > 1e-14
        ax.loglog(ks[keep][1:], c[keep][1:], color=f"C{i}", lw=1, label=rf"$\lambda={lam:g}$")
    ax.set(xlabel="iteration $k$", ylabel=r"$f(\gamma_k)-f(\gamma^\star)$", ylim=(1e-14, 1e4))
    ax.legend(fontsize=7)
    ax.grid(alpha=0.2)
    fig.savefig(out / "convergence.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
