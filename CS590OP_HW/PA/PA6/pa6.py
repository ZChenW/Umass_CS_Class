import csv
import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/pa6-matplotlib")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
M, N, K = 100, 50, 5
MISSING = -10                 # marks an unobserved entry of Y
A = 2.0                       # the bound a in ||X||_inf <= a
T = 2.0                       # ADMM step size t
MAXIT, TOL = 1000, 1e-6       # outer (ADMM) iterations
IN_MAXIT, IN_TOL = 100, 1e-3  # inner (proximal gradient) iterations
TAUS = (0, 0.3, 1, 2, 3, 4, 5, 10)
ZERO = 1e-4                   # singular values below this count as zero
USER = 6                      # the 7-th user (row index 6)
BLUE = "#257de0"
RAMP = ["#84b9f3", "#519ced", "#257de0", "#1b64be", "#0f4a96", "#0e3d7e"]  # light -> dark


# Step 1: data. R is the full rating matrix (called Z in the handout).
def make_data():
    np.random.seed(0)
    U = np.random.uniform(size=(M, K))
    V = np.random.uniform(size=(K, N))
    R = U @ V                                          # rank K
    R = 4 * (R - R.min()) / (R.max() - R.min()) - 2    # scale to [-2, 2]
    R = np.round(R)                                    # ratings in {-2, -1, 0, 1, 2}
    Y = R.copy()
    hidden = np.random.choice(M * N, int(0.8 * M * N), replace=False)
    Y.flat[hidden] = MISSING                           # remove 80% of the entries
    return R, Y


def rel_change(new, old):
    return np.linalg.norm(new - old) / max(np.linalg.norm(old), 1e-300)


def svt(V, thr):
    # prox of thr * ||.||_*: soft-threshold the singular values (the PA3 prox)
    U, s, Vt = np.linalg.svd(V, full_matrices=False)
    return (U * np.maximum(s - thr, 0)) @ Vt


def x_update(X, Yo, W, B, a, t):
    # Proximal gradient for  min 0.5 ||W * (X - Y)||^2 + t/2 ||X - B||^2  s.t. ||X||_inf <= a,
    # where B = Z - Gamma. The gradient is Lipschitz with L = 1 + t, so the step is 1 / (1 + t).
    # The prox of the constraint is clipping to [-a, a] (as in the 1-D TV dual problem).
    ss = 1 / (1 + t)
    for _ in range(IN_MAXIT):
        X_new = np.clip(X - ss * (W * (X - Yo) + t * (X - B)), -a, a)
        done = rel_change(X_new, X) < IN_TOL
        X = X_new
        if done:
            break
    return X


def mc_admm(Y, lam, a, maxit, tol, history=None):
    # Y is the input matrix
    # lam and a are the parameters
    # history: optional list that receives (X, Z) after every iteration
    W = (Y != MISSING).astype(float)  # 1 on observed entries, 0 elsewhere
    Yo = W * Y                        # observed ratings, 0 elsewhere
    X = np.zeros_like(Yo)
    Z = np.zeros_like(Yo)
    G = np.zeros_like(Yo)             # scaled dual variable Gamma
    for _ in range(maxit):
        X_old, Z_old = X, Z
        X = x_update(X, Yo, W, Z - G, a, T)  # X-subproblem
        Z = svt(X + G, lam / T)              # Z-subproblem
        G = G + X - Z                        # dual update
        if history is not None:
            history.append((X, Z))
        if rel_change(X, X_old) < tol and rel_change(Z, Z_old) < tol:
            break
    return X


def load_titles():
    # column j = movie ranked j on the IMDb "Lowest rated movies" chart
    with (ROOT / "data" / "imdb_bottom100.csv").open() as fh:
        rows = sorted(csv.DictReader(fh), key=lambda r: int(r["rank"]))
    return [f"{r['title']} ({r['year']})" for r in rows[:N]]


def tidy(ax):
    ax.grid(color="#e6e6e6", lw=0.5)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def main():
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    plt.rcParams.update({"font.size": 9})
    R, Y = make_data()
    W = Y != MISSING
    print(f"observed entries: {W.sum()} of {M * N}")
    print(f"inner step size = 1 / (1 + t) = {1 / (1 + T):.4f}")

    # Q1: singular values of the final X for each tau.
    results, rows = {}, []
    for tau in TAUS:
        hist = []
        X = mc_admm(Y, tau, A, MAXIT, TOL, hist)
        sv = np.linalg.svd(X, compute_uv=False)
        rank = np.count_nonzero(sv > ZERO)
        results[tau] = (X, sv, len(hist), hist if tau == 5 else None)
        print(f"tau={tau:<4g} iterations={len(hist):4d} rank={rank:2d} sv[:4]={np.round(sv[:4], 2)} "
              f"largest 'zero' sv={sv[rank:].max() if rank < N else 0:.1e} max|X|={np.abs(X).max():.2f}")
        top = " & ".join(f"{v:.2f}" if v > ZERO else "0" for v in sv[:3])
        star = "$^*$" if len(hist) == MAXIT else ""
        rows.append(f"{tau:g} & {len(hist)}{star} & {rank} & {top}" + r" \\")
    (out / "q1_table.tex").write_text("\n".join(rows + [r"\bottomrule"]) + "\n")

    fig, axes = plt.subplots(2, 4, figsize=(7.2, 4.0), sharex=True, sharey=True, layout="constrained")
    idx = np.arange(1, N + 1)
    for ax, tau in zip(axes.flat, TAUS):
        sv = np.maximum(results[tau][1], 1e-16)
        big = sv > ZERO
        tidy(ax)
        ax.axhline(ZERO, color="#666666", lw=0.6, ls=":")
        ax.semilogy(idx[big], sv[big], "o", ms=3.5, color=BLUE)
        ax.semilogy(idx[~big], sv[~big], "o", ms=2.5, mfc="none", mec=BLUE, mew=0.6)
        ax.set_title(rf"$\tau={tau:g}$: rank {big.sum()}")
    axes[0, 0].set_ylim(1e-16, 3e2)
    for ax in axes[1]:
        ax.set_xlabel("index $i$")
    for ax in axes[:, 0]:
        ax.set_ylabel(r"$\sigma_i(X)$")
    fig.savefig(out / "q1_singular_values.pdf")
    plt.close(fig)

    # Q2: tau = 5, the last 50 iterations before convergence.
    _, _, k_end, hist = results[5]
    picks = list(range(k_end - 50, k_end + 1, 10))
    svs, excess = [], []
    print(f"Q2: tau=5 converged in {k_end} iterations")
    for k in picks:
        Xk, Zk = hist[k - 1]
        sv, svz = np.linalg.svd(Xk, compute_uv=False), np.linalg.svd(Zk, compute_uv=False)
        svs.append(sv)
        excess.append(np.abs(Zk).max() - A)
        print(f"  k={k}: sigma_1(X)={sv[0]:.4f} sigma_2(X)={sv[1]:.2e} max|X|={np.abs(Xk).max():.4f} "
              f"max|Z|={np.abs(Zk).max():.7f} rank(Z)={np.count_nonzero(svz > ZERO)}")

    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8), layout="constrained")
    ax = axes[0]
    tidy(ax)
    for k, sv, c in zip(picks, svs, RAMP):
        ax.semilogy(idx, sv, "-o", color=c, ms=2, lw=0.9, label=f"$k={k}$")
    ax.set(xlabel="index $i$", ylabel=r"$\sigma_i(X_k)$", ylim=(1e-7, 1e2),
           title="(a) singular values of $X_k$")
    ax.legend(fontsize=7, frameon=False, ncol=2)
    ax = axes[1]
    tidy(ax)
    ax.semilogy(picks, excess, "-o", color=BLUE, ms=4)
    ax.set(xlabel="iteration $k$", ylabel=r"$\max|Z_k|-a$",
           title=r"(b) how far $Z_k$ is outside $[-a,a]$")
    fig.savefig(out / "q2_iterations.pdf")
    plt.close(fig)

    # Q3: tau = 2, the 7-th user, top 3 unrated movies.
    titles = load_titles()
    X2 = results[2][0]
    rated, unrated = np.flatnonzero(W[USER]), np.flatnonzero(~W[USER])
    print(f"Q3: user 7 rated {len(rated)} movies with ratings {Y[USER, rated].astype(int).tolist()}")
    best = unrated[np.argsort(-X2[USER, unrated])][:3]
    rows = []
    for r, j in enumerate(best, 1):
        print(f"  #{r}: column {j + 1}, predicted {X2[USER, j]:+.3f}, {titles[j]}")
        rows.append(f"{r} & {j + 1} & {titles[j]} & ${X2[USER, j]:+.3f}$" + r" \\")
    (out / "q3_table.tex").write_text("\n".join(rows + [r"\bottomrule"]) + "\n")


if __name__ == "__main__":
    main()
