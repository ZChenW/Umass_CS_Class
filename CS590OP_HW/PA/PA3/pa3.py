import json
import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

ROOT = Path(__file__).resolve().parent
MAXIT, TOL = 100, 1e-12


def proj_ellipsoid(y, mu, F, maxit=MAXIT, tol=TOL):
    """
    Project the point y onto the ellipsoid defined by mean mu and matrix F,
    i.e. {x : (x - mu)^T F (x - mu) <= 1} with F positive semidefinite.

    KKT: x(lam) = mu + (I + lam F)^{-1} (y - mu), lam >= 0. When y is outside,
    lam > 0 solves phi(lam) = (x(lam) - mu)^T F (x(lam) - mu) - 1 = 0, and we
    find this root with Newton's method starting from lam = 0.
    """
    y = np.asarray(y, dtype=float)
    mu = np.asarray(mu, dtype=float)
    d, Q = np.linalg.eigh(F)
    d = np.maximum(d, 0.0)  # F is PSD; drop round-off negative eigenvalues
    z = Q.T @ (y - mu)
    c = d * z**2

    def phi(lam):
        return float(np.sum(c / (1 + lam * d) ** 2) - 1)

    def dphi(lam):
        return float(-2 * np.sum(c * d / (1 + lam * d) ** 3))

    lam = 0.0
    history = [(lam, phi(lam))]
    if history[0][1] <= 0:  # y is already in the ellipsoid
        return y.copy(), lam, np.array(history)
    for _ in range(maxit):
        lam -= history[-1][1] / dphi(lam)
        history.append((lam, phi(lam)))
        if abs(history[-1][1]) < tol:
            break
    x = mu + Q @ (z / (1 + lam * d))
    return x, lam, np.array(history)


def sci(v):
    if v == 0:
        return "$0$"
    mantissa, exponent = f"{v:.2e}".split("e")
    return rf"${mantissa}\times10^{{{int(exponent)}}}$"


def write_report_data(results, history, out):
    rows = [r"\begin{tabular}{rrr}", r"\toprule",
            r"$k$ & $\lambda_k$ & $\varphi(\lambda_k)$\\", r"\midrule"]
    for k, (lam, value) in enumerate(history):
        rows.append(f"{k} & {lam:.12f} & {sci(value)}" + r" \\")
    rows.extend([r"\bottomrule", r"\end{tabular}"])
    (out / "newton_table.tex").write_text("\n".join(rows) + "\n")
    numbers = {
        "Xvec": ",\\ ".join(f"{v:.6f}" for v in results["x"]),
        "Lam": f"{results['lambda']:.9f}",
        "Iters": str(results["newton_iterations"]),
        "Outside": f"{results['outside_value']:.6f}",
        "Stationarity": sci(results["stationarity_residual"]),
        "EigMin": f"{results['F_eigenvalues'][0]:.4f}",
        "EigMax": f"{results['F_eigenvalues'][-1]:.4f}",
    }
    (out / "numbers.tex").write_text("\n".join(
        rf"\newcommand{{\{name}}}{{{value}}}" for name, value in numbers.items()) + "\n")


def main():
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    with np.load(ROOT / "data" / "proje.npz", allow_pickle=False) as data:
        y, F, mu = data["y"], data["F"], data["mu"]

    x, lam, history = proj_ellipsoid(y, mu, F)
    constraint = float((x - mu) @ F @ (x - mu))
    stationarity = float(np.linalg.norm(x - y + lam * F @ (x - mu)))

    # Part (a) check: with mu = 0 and F = I the answer must be y / ||y||.
    x_ball, lam_ball, _ = proj_ellipsoid(y, np.zeros_like(y), np.eye(y.size))
    ball_error = float(np.linalg.norm(x_ball - y / np.linalg.norm(y)))

    np.set_printoptions(precision=10, floatmode="fixed")
    lines = [
        f"(y-mu)^T F (y-mu) = {(y - mu) @ F @ (y - mu):.6f}  (> 1, y is outside)",
        f"Newton iterations = {len(history) - 1}, lambda* = {lam:.12f}",
        f"x = {x}",
        f"(x-mu)^T F (x-mu) = {constraint:.15f}",
        f"||x - y + lambda* F (x-mu)|| = {stationarity:.2e}",
        f"||x - y|| = {np.linalg.norm(x - y):.10f}",
        f"Part (a) check (mu=0, F=I): ||x - y/||y|||| = {ball_error:.2e}",
        f"  lambda = {lam_ball:.12f}, ||y|| - 1 = {np.linalg.norm(y) - 1:.12f}",
    ]
    text = "\n".join(lines)
    print(text, flush=True)
    (out / "output.txt").write_text(text + "\n")

    results = {
        "x": x.tolist(),
        "lambda": lam,
        "newton_iterations": len(history) - 1,
        "newton_history": history.tolist(),
        "outside_value": float((y - mu) @ F @ (y - mu)),
        "constraint_value": constraint,
        "stationarity_residual": stationarity,
        "distance": float(np.linalg.norm(x - y)),
        "F_eigenvalues": np.linalg.eigvalsh(F).tolist(),
        "part_a_check": {"error": ball_error, "lambda": lam_ball,
                         "norm_y_minus_1": float(np.linalg.norm(y) - 1)},
        "settings": {"maxit": MAXIT, "tol": TOL, "lambda_init": 0.0,
                     "numpy_version": np.__version__},
    }
    (out / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    write_report_data(results, history, out)
    print("\nSaved numerical results in", out, flush=True)


if __name__ == "__main__":
    main()
