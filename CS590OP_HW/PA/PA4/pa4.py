import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/pa4-matplotlib")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
MAXIT, TOL = 10000, 1e-15  # same as PA1
LAMS = (0, 0.5, 1, 3, 10, 20, 50, 100)
MS = (5, 10, 20, 30, 50, 100, 500)
COLOR = {"l1": "C0", "l2": "C1"}
NAME = {"l1": r"$\ell_1$", "l2": "ridge"}

# Step 2: total objectives, gradient of the smooth part, proximal operators.
f_l1 = lambda y, A, x, lam: 0.5 * np.sum((y - A @ x) ** 2) + lam * np.abs(x).sum()
f_l2 = lambda y, A, x, lam: 0.5 * np.sum((y - A @ x) ** 2) + 0.5 * lam * (x @ x)
fp = lambda y, A, x: A.T @ (A @ x - y)
prox_l1 = lambda z, t, lam: np.sign(z) * np.maximum(np.abs(z) - t * lam, 0.0)
prox_l2 = lambda z, t, lam: z / (1 + t * lam)
REG = {"l1": (f_l1, prox_l1), "l2": (f_l2, prox_l2)}


def prox_gd(f, fp, prox, y, A, lam, x_init, ss, maxit, tol, keep=()):
    # keep: iterations whose (before prox, after prox) pair is saved for Q3
    x = np.array(x_init, dtype=float)
    values, saved = [f(y, A, x, lam)], {}
    for k in range(1, maxit + 1):
        z = x - ss * fp(y, A, x)  # gradient step on 0.5 ||y - Ax||^2
        x = prox(z, ss, lam)      # proximal step on the regularizer
        values.append(f(y, A, x, lam))
        if k in keep:
            saved[k] = (z, x)
        if abs(values[-1] - values[-2]) / max(abs(values[-2]), 1e-300) < tol:
            break
    saved[k] = (z, x)
    return x, k, saved


def solve(reg, y, A, lam, keep=()):
    f, prox = REG[reg]
    ss = 1 / np.linalg.norm(A, 2) ** 2  # 1/L with L = sigma_max(A)^2
    return prox_gd(f, fp, prox, y, A, lam, np.zeros(A.shape[1]), ss, MAXIT, TOL, keep)


def summary(reg, x, k, x_true):
    return (f"{reg}: error={np.linalg.norm(x - x_true):.3f}, "
            f"nonzeros={np.count_nonzero(x):3d}, "
            f"found={np.count_nonzero(x[x_true != 0])}/5, iters={k}")


def stems(ax, x, x_true, color):
    nz, s = np.flatnonzero(x), np.flatnonzero(x_true)
    ax.axhline(0, color="0.8", lw=0.5)
    ax.vlines(nz, 0, x[nz], color=color, lw=0.8)
    ax.plot(nz, x[nz], ".", color=color, ms=2.5)
    ax.plot(s, x_true[s], "o", mfc="none", mec="k", ms=4.5, mew=0.8)
    ax.tick_params(labelsize=7)


def legend(fig, *extra):
    original = plt.Line2D([], [], ls="", marker="o", mfc="none", mec="k", label="original")
    fig.legend(handles=[original, *extra], loc="outside upper center",
               ncol=len(extra) + 1, fontsize=8)


def main():
    out = ROOT / "results"
    out.mkdir(exist_ok=True)

    # Step 3: data.
    np.random.seed(0)
    M, N = 30, 100
    A = np.random.normal(0, 1, (M, N))
    x_true = np.zeros(N)
    support = np.sort(np.random.choice(N, 5, replace=False))
    x_true[support] = np.random.uniform(1, 2, 5)
    noise = np.random.normal(0, 1, M)
    y = A @ x_true + noise

    # Q1: constant step 1/L.
    L = np.linalg.norm(A, 2) ** 2
    print(f"support = {support}, values = {x_true[support].round(3)}")
    print(f"L = sigma_max(A)^2 = {L:.4f}, step = 1/L = {1 / L:.6f}")
    print(f"||A^T y||_inf = {np.abs(A.T @ y).max():.2f}, dist(x, range(A^T)) = "
          f"{np.linalg.norm(x_true - np.linalg.pinv(A) @ (A @ x_true)):.3f}")

    # Q2: lambda sweep; left half lambda <= 3, right half lambda >= 10.
    fig, axes = plt.subplots(4, 4, figsize=(7.2, 4.6), sharex=True, sharey=True,
                             layout="constrained")
    errors = []
    for i, lam in enumerate(LAMS):
        for c, reg in enumerate(REG):
            x, k, _ = solve(reg, y, A, lam)
            error = np.linalg.norm(x - x_true)
            if reg == "l1":
                errors.append(error)
            ax = axes[i % 4, 2 * (i // 4) + c]
            stems(ax, x, x_true, COLOR[reg])
            ax.set_title(rf"{NAME[reg]}, $\lambda={lam:g}$: error {error:.2f}", fontsize=8)
            print(f"lam={lam:<4g} {summary(reg, x, k, x_true)}")
    legend(fig, *(plt.Line2D([], [], color=COLOR[r], marker=".", label=NAME[r] + " estimate")
                  for r in REG))
    fig.savefig(out / "signals_lambda.pdf")
    plt.close(fig)
    best = LAMS[int(np.argmin(errors))]
    print(f"lowest l1 error at lambda = {best:g}")

    # Q3: x before and after the l1 proximal operator.
    t = 1 / L
    _, _, saved = solve("l1", y, A, best, keep=(1, 10, 50))
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.0), sharey=True, layout="constrained")
    for ax, (k, (z, x)) in zip(axes, sorted(saved.items())):
        ax.axhspan(-t * best, t * best, color="C3", alpha=0.3, lw=0)
        ax.plot(z, ".", color="0.55", ms=2.5)
        stems(ax, x, x_true, "C0")
        ax.set_title(f"k = {k}: {np.count_nonzero(x)} nonzeros", fontsize=8)
        print(f"k={k}: nonzeros after prox = {np.count_nonzero(x)}")
    legend(fig, plt.Line2D([], [], ls="", marker=".", color="0.55", label="before prox $z_k$"),
           plt.Line2D([], [], marker=".", color="C0", label="after prox $x_k$"),
           plt.Rectangle((0, 0), 1, 1, color="C3", alpha=0.3,
                         label=r"$|z_j| \leq t\lambda$ (set to 0)"))
    fig.savefig(out / "prox_steps.pdf")
    plt.close(fig)

    # Q4: same x, first m rows of a 500 x 100 design. Rows 1-30 and their
    # noise are the Step 3 data; the other rows are drawn with seed 1.
    np.random.seed(1)
    extra = max(MS) - M
    A_all = np.vstack([A, np.random.normal(0, 1, (extra, N))])
    noise_all = np.concatenate([noise, np.random.normal(0, 1, extra)])
    errs = {reg: [] for reg in REG}
    for m in MS:
        Am = A_all[:m]
        ym = Am @ x_true + noise_all[:m]
        for reg in REG:
            x, k, _ = solve(reg, ym, Am, best)
            errs[reg].append(np.linalg.norm(x - x_true))
            print(f"M={m:<3d} {summary(reg, x, k, x_true)}, "
                  f"|x_j|>0.1: {np.count_nonzero(np.abs(x) > 0.1)}")
    fig, ax = plt.subplots(figsize=(3.2, 2.3), layout="constrained")
    for reg in REG:
        ax.semilogx(MS, errs[reg], "o-", ms=3.5, color=COLOR[reg], label=NAME[reg])
    ax.axvline(N, color="0.6", lw=0.8)
    ax.set(xlabel="observations $M$", ylabel=r"$\|\hat x - x\|_2$", ylim=(0, 3.6),
           title=rf"$\lambda = {best:g}$")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.2)
    fig.savefig(out / "error_M.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
