import os
import timeit
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/pa1-matplotlib")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
MAXIT, TOL = 10000, 1e-15


def f(y, A, x):
    z = A @ x
    with np.errstate(over="ignore", invalid="ignore"):
        return float(np.exp(z).sum() - y @ z)


def fp(y, A, x):
    return A.T @ (np.exp(A @ x) - y)


def gd_const_ss(f, fp, y, A, x_init, ss, maxit, tol):
    x = np.array(x_init, dtype=float)
    values, first = [f(y, A, x)], [x[0]]
    for _ in range(maxit):
        x = x - ss * fp(y, A, x)
        value = f(y, A, x)
        values.append(value)
        first.append(x[0])
        if not np.isfinite(value):
            break
        if abs(value - values[-2]) / max(abs(values[-2]), 1e-300) < tol:
            break
    return x, np.array(values), np.array(first)


def gd_ls(f, fp, y, A, x_init, ss_init, maxit, tol):
    x = np.array(x_init, dtype=float)
    values, first = [f(y, A, x)], [x[0]]
    for _ in range(maxit):
        g = fp(y, A, x)
        step = ss_init
        value = f(y, A, x - step * g)
        while not np.isfinite(value) or value > values[-1] - 0.5 * step * (g @ g):
            step *= 0.5
            if step == 0:
                raise RuntimeError("Backtracking step underflowed")
            value = f(y, A, x - step * g)
        x = x - step * g
        values.append(value)
        first.append(x[0])
        if abs(value - values[-2]) / max(abs(values[-2]), 1e-300) < tol:
            break
    return x, np.array(values), np.array(first)


def run(method, y, A, start, step):
    result = []
    seconds = timeit.timeit(lambda: result.append(
        method(f, fp, y, A, start, step, MAXIT, TOL)), number=1)
    x, values, first = result[0]
    return x, values, first, seconds


def main():
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    np.random.seed(0)
    A = np.random.normal(0, 0.5, (200, 5))
    x_true = np.random.normal(0, 0.5, 5)
    y = np.random.poisson(np.exp(A @ x_true))
    start = np.zeros(5)

    print("True x:", x_true)
    x_const, values, _, seconds = run(gd_const_ss, y, A, start, 0.01)
    print("Constant GD:", x_const, "updates:", len(values)-1, "seconds:", seconds)
    x_ls, values, _, seconds = run(gd_ls, y, A, start, 1.0)
    print("Backtracking:", x_ls, "updates:", len(values)-1, "seconds:", seconds)

    # Q1: constant steps
    for step in (0.005, 0.01, 0.02, 0.025, 0.03, 0.04):
        x, values, _, _ = run(gd_const_ss, y, A, start, step)
        print("step:", step, "updates:", len(values)-1,
              "objective:", values[-1], "distance to backtracking:", np.linalg.norm(x-x_ls))

    # Q2: different seeds, same A
    for seed in (1, 2, 3, 4):
        np.random.seed(seed)
        truth = np.random.normal(0, 0.5, 5)
        observations = np.random.poisson(np.exp(A @ truth))
        ref, _, _, _ = run(gd_ls, observations, A, start, 1.0)
        x, values, _, _ = run(gd_const_ss, observations, A, start, 0.025)
        print("seed:", seed, "updates:", len(values)-1,
              "objective:", values[-1], "distance to backtracking:", np.linalg.norm(x-ref))

    # Q3: divergence
    _, values, first, _ = run(gd_const_ss, y, A, start, 0.04)
    k = np.arange(len(values))
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.2), constrained_layout=True)
    finite = np.isfinite(values)
    axes[0].semilogy(k[finite], values[finite], "o-")
    axes[0].set(xlabel="Iteration", ylabel="Objective (log scale)")
    axes[0].text(0.04, 0.94, f"Overflow at iteration {k[-1]}",
                 transform=axes[0].transAxes, va="top")
    axes[1].plot(k, first, "o-")
    axes[1].set_yscale("symlog", linthresh=1)
    axes[1].set(xlabel="Iteration", ylabel=r"$x_1$ (symmetric log scale)")
    fig.suptitle("Divergence with constant step 0.04 (original seed-0 data)")
    fig.savefig(out / "divergence.pdf")
    np.savez(out / "divergence.npz", objective=values, coefficient=first)
    plt.close(fig)

    # Q4: different initializations
    np.random.seed(7)
    starts = [np.zeros(5), np.ones(5), -np.ones(5), np.random.normal(0, 5, 5)]
    for initial in starts:
        x, values, _, _ = run(gd_ls, y, A, initial, 1.0)
        print("initial:", initial, "updates:", len(values)-1,
              "distance to zero-initialized solution:", np.linalg.norm(x-x_ls))

    # Q5: image recovery
    with np.load(ROOT / "data" / "noisy.npz") as data:
        image_A, image_y = data["A"], data["y"]
    x, values, first, seconds = run(gd_ls, image_y, image_A,
                                  np.zeros(image_A.shape[1]), 1.0)
    print("Image updates:", len(values)-1, "seconds:", seconds, "objective:", values[-1])
    image = x.reshape(40, 40)
    np.save(out / "recovered.npy", image)
    np.savez(out / "image_history.npz", objective=values, coefficient=first)
    fig, ax = plt.subplots(figsize=(3.5, 3.5), constrained_layout=True)
    ax.imshow(image, cmap="gray", interpolation="nearest")
    ax.set_title("Recovered 40 x 40 signal")
    ax.axis("off")
    fig.savefig(out / "recovered.png", dpi=200)
    fig.savefig(out / "recovered.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
