import json
import os
import timeit
from pathlib import Path

# One BLAS thread makes the small matrix benchmarks more consistent.
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ.setdefault("MPLCONFIGDIR", "/tmp/pa2-matplotlib")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
MAXIT, TOL = 10000, 1e-15


def sigmoid(z):
    return np.exp(-np.logaddexp(0.0, -z))


def f(y, A, x):
    return float(np.logaddexp(0.0, -(2 * y - 1) * (A @ x)).sum())


def fp(y, A, x):
    return A.T @ (sigmoid(A @ x) - y)


def fpp(y, A, x):
    p = sigmoid(A @ x)
    return A.T @ ((p * (1 - p))[:, None] * A)


def gd_ls(f, fp, y, A, x_init, ss_init, maxit, tol):
    x = np.array(x_init, dtype=float)
    values = [f(y, A, x)]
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
        if abs(value - values[-2]) / max(abs(values[-2]), 1e-300) < tol:
            break
    return x, np.array(values)


def nt(f, fp, fpp, y, X, x_init, maxit, tol):
    x = np.array(x_init, dtype=float)
    values = [f(y, X, x)]
    for _ in range(maxit):
        # Basic Newton: unit step, explicit inverse as required by the handout.
        x = x - np.linalg.inv(fpp(y, X, x)) @ fp(y, X, x)
        value = f(y, X, x)
        values.append(value)
        if abs(value - values[-2]) / max(abs(values[-2]), 1e-300) < tol:
            break
    return x, np.array(values)


def run(method, y, A, step=None, repeats=3):
    start = np.zeros(A.shape[1])
    if method is nt:
        args = (f, fp, fpp, y, A, start, MAXIT, TOL)
    else:
        args = (f, fp, y, A, start, step, MAXIT, TOL)
    times, outputs = [], []
    for _ in range(repeats):
        times.append(timeit.timeit(lambda: outputs.append(method(*args)), number=1))
    middle = int(np.argsort(times)[len(times) // 2])
    x, values = outputs[middle]
    updates = len(values) - 1
    relative = abs(values[-1] - values[-2]) / max(abs(values[-2]), 1e-300)
    stats = {
        "objective": float(values[-1]),
        "iterations": updates,
        "seconds": times[middle],
        "seconds_per_iteration": times[middle] / updates,
        "timing_samples": times,
        "relative_change": float(relative),
        "converged": bool(relative < TOL),
        "gradient_norm": float(np.linalg.norm(fp(y, A, x))),
    }
    print(f"{method.__name__:5s}: f={values[-1]:.12f}, updates={updates}, "
          f"time={times[middle]:.6f}s, per update={times[middle]/updates:.6f}s, "
          f"stop={'tolerance' if relative < TOL else 'iteration limit'}", flush=True)
    return x, values, stats


def write_report_data(results, out):
    rows = [r"\begin{tabular}{llrrrr}", r"\toprule",
            r"$(M,N)$ & Method & Final objective & Updates & Time (s) & ms/update\\",
            r"\midrule"]
    for key in ("M100_N20", "M10000_N20", "M10000_N100"):
        case = results[key]
        for method, label in (("gd", "GD + LS"), ("newton", "Newton")):
            s = case[method]
            rows.append(f"{case['M']}, {case['N']} & {label} & "
                        f"{s['objective']:.9f} & {s['iterations']} & "
                        f"{s['seconds']:.6f} & {1000*s['seconds_per_iteration']:.4f}"
                        + r" \\")
    rows.extend([r"\bottomrule", r"\end{tabular}"])
    (out / "synthetic_table.tex").write_text("\n".join(rows) + "\n")
    s = results["image"]
    numbers = {"ImageObjective": f"{s['objective']:.9f}",
               "ImageIterations": str(s["iterations"]),
               "ImageSeconds": f"{s['seconds']:.3f}",
               "ImageRelative": f"{s['relative_change']:.7f}",
               "ImageMargin": f"{s['min_signed_margin']:.3f}"}
    (out / "image_numbers.tex").write_text("\n".join(
        rf"\newcommand{{\{name}}}{{{value}}}" for name, value in numbers.items()) + "\n")


def main():
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    results, histories = {}, {}
    fig, axes = plt.subplots(1, 3, figsize=(10, 3), constrained_layout=True)

    # Reset to seed 0 for each problem size; both solvers use identical data.
    for ax, (M, N) in zip(axes, ((100, 20), (10000, 20), (10000, 100))):
        np.random.seed(0)
        A = np.random.normal(0, 1, (M, N))
        x_true = np.random.normal(0, 1, N)
        y = np.random.binomial(1, sigmoid(A @ x_true))
        clock = timeit.default_timer()
        step = 400 / np.linalg.svd(A, compute_uv=False)[0] ** 2
        setup_seconds = timeit.default_timer() - clock
        key = f"M{M}_N{N}"
        print(f"\nM={M}, N={N}, ss_init={step:.12g}", flush=True)
        x_gd, gd_values, gd_stats = run(gd_ls, y, A, step)
        x_nt, nt_values, nt_stats = run(nt, y, A)
        results[key] = {
            "M": M, "N": N, "ss_init": float(step),
            "step_setup_seconds": setup_seconds,
            "gd": gd_stats, "newton": nt_stats,
            "solution_distance": float(np.linalg.norm(x_gd - x_nt)),
        }
        histories[key + "_gd"] = gd_values
        histories[key + "_newton"] = nt_values
        np.savez(out / (key + ".npz"), x_true=x_true, y=y,
                 x_gd=x_gd, x_newton=x_nt, gd=gd_values, newton=nt_values)
        # The floor only affects the display of the last few roundoff-size gaps.
        best = min(gd_values[-1], nt_values[-1])
        ax.semilogy(np.maximum(gd_values - best, 1e-12), label="GD + line search")
        ax.semilogy(np.maximum(nt_values - best, 1e-12), label="Newton")
        ax.set(title=f"M={M}, N={N}", xlabel="Iteration", ylabel="Objective gap")
        ax.legend(fontsize=8)
        ax.grid(alpha=0.2)
    fig.savefig(out / "convergence.pdf")
    fig.savefig(out / "convergence.png", dpi=160)
    plt.close(fig)

    # Q3: gradient descent avoids forming/inverting a 1600 x 1600 Hessian.
    with np.load(ROOT / "data" / "noisy1.npz", allow_pickle=False) as data:
        A, y = data["A"], data["y"]
    print(f"\nImage data: M={A.shape[0]}, N={A.shape[1]}", flush=True)
    clock = timeit.default_timer()
    step = 400 / np.linalg.svd(A, compute_uv=False)[0] ** 2
    setup_seconds = timeit.default_timer() - clock
    print(f"ss_init={step:.12g}, step setup={setup_seconds:.3f}s", flush=True)
    x, values, stats = run(gd_ls, y, A, step, repeats=1)
    margins = (2 * y - 1) * (A @ x)
    stats.update({"M": A.shape[0], "N": A.shape[1], "ss_init": float(step),
                  "step_setup_seconds": setup_seconds,
                  "min_signed_margin": float(margins.min()),
                  "training_errors": int(np.count_nonzero(margins <= 0))})
    results["image"] = stats
    histories["image_gd"] = values
    image = x.reshape(40, 40)
    np.save(out / "recovered.npy", image)
    fig, ax = plt.subplots(figsize=(3.5, 3.5), constrained_layout=True)
    ax.imshow(image, cmap="gray", interpolation="nearest")
    ax.set_title("Recovered 40 x 40 image")
    ax.axis("off")
    fig.savefig(out / "recovered.pdf")
    fig.savefig(out / "recovered.png", dpi=200)
    plt.close(fig)
    np.savez(out / "histories.npz", **histories)
    results["settings"] = {
        "maxit": MAXIT, "tol": TOL, "seed_per_problem": 0,
        "blas_threads": 1, "synthetic_timing_repeats": 3,
        "numpy_version": np.__version__,
    }
    (out / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    write_report_data(results, out)
    print("\nSaved numerical results and figures in", out, flush=True)


if __name__ == "__main__":
    main()
