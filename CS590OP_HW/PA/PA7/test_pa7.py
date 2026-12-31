"""Independent numerical checks for the baseline and Gibbs conditionals."""

import unittest
import numpy as np
from numpy.testing import assert_allclose, assert_array_equal
from scipy.integrate import quad_vec
from scipy.optimize import minimize

import pa7


def reference_means(X, response):
    """Integrate over log variance after marginalizing the Gaussian beta."""
    # Given s, response ~ N(0, XX' + sI). Work in its eigenbasis.
    eig, U = np.linalg.eigh(X @ X.T)
    rotated = U.T @ response
    XtX, Xty = X.T @ X, X.T @ response

    def log_density(u):
        s = np.exp(u)
        v = eig + s
        return -u - 1/s - 0.5 * np.sum(np.log(v) + rotated**2/v)

    def moments(u):
        s = np.exp(u)
        m = np.linalg.solve(XtX + s*np.eye(len(Xty)), Xty)
        return np.exp(log_density(u) - log_density(0)) * np.r_[1., s, m]

    vals, _ = quad_vec(moments, -8, 8, epsrel=1e-10)
    return vals[2:]/vals[0], vals[1]/vals[0]


class Tests(unittest.TestCase):
    def test_colab_design(self):
        X, response, truth = pa7.template_data()
        self.assertEqual(X.shape, (100, 10))
        ols, v = pa7.linreg_ols(X, response)
        self.assertAlmostEqual(np.linalg.norm(ols - truth), 0.16408857710520286)
        assert_allclose(ols, np.linalg.lstsq(X, response, rcond=None)[0])
        self.assertAlmostEqual(v, np.mean((response - X @ ols)**2))
        Xin, y = pa7.probit_data(X, response)
        mask = np.isnan(Xin)
        self.assertEqual(mask.sum(), 263)
        assert_array_equal(Xin[~mask], X[~mask])
        assert_array_equal(y, response > 0)
        self.assertTrue(np.isfinite(X).all())

    def test_linear_posterior(self):
        X, y, _ = pa7.template_data()
        beta, s, chain, variances = pa7.linreg_B(X, y, 1000, return_chain=True)
        self.assertEqual(chain.shape, (1000, 10))
        self.assertTrue((variances > 0).all())
        assert_allclose(chain[500:].mean(0), beta)
        self.assertAlmostEqual(variances[500:].mean(), s)
        exact_beta, exact_s = reference_means(X, y)
        assert_allclose(beta, exact_beta, atol=0.02)
        self.assertAlmostEqual(s, exact_s, delta=0.03)
        X, y, _ = pa7.template_data()
        out, v = pa7.linreg_B(X, y, 1000)
        assert_allclose(out, beta)
        self.assertAlmostEqual(v, s)

    def test_baseline(self):
        Xin, y = pa7.probit_data(*pa7.template_data()[:2])
        X = Xin.copy()
        for col in X.T:
            col[np.isnan(col)] = col[np.isfinite(col)].mean()
        assert_allclose(pa7.mean_fill(Xin), X)
        # An independent optimizer on the same observed-column imputation.
        ref = minimize(lambda b: np.sum(np.logaddexp(0, X @ b) - y * (X @ b)),
                       np.zeros(X.shape[1]), method="BFGS")
        assert_allclose(pa7.logreg_misx(Xin, y), ref.x, atol=1e-6)

    def test_truncation(self):
        r = np.random.default_rng(1)
        sides = np.tile([0, 1], (50000, 1))
        z = pa7.truncrandn(0., 4., sides, r)
        assert_array_equal(z > 0, sides)
        assert_allclose(z.mean(axis=0), np.array([-2, 2])*np.sqrt(2/np.pi),
                        atol=0.02)
        tails = pa7.truncrandn(np.array([-40., 40.]), 1., [1, 0], r)
        self.assertTrue(np.isfinite(tails).all() and tails[0] > 0 > tails[1])

    def test_beta_normal(self):
        X = np.array([[1., 2.], [0., 1.], [-1., -1.]])
        z = np.array([0.1, -0.4, 1.2])
        Q = np.eye(2) + X.T @ X
        h = X.T @ z
        draws = pa7.draw_normal(Q, np.tile(h, (60000, 1)), np.random.default_rng(2))
        assert_allclose(draws.mean(0), np.linalg.solve(Q, h), atol=0.012)
        assert_allclose(np.cov(draws.T), np.linalg.inv(Q), atol=0.012)

    def test_missing_given_observations_and_z(self):
        # Condition the joint Gaussian of (x,z) using a covariance Schur
        # complement, independently of the precision implementation in pa7.
        mu = np.array([0.2, 0.3, -0.4])
        b = np.array([0.6, -0.8, 0.9])
        S = np.array([[1., 0.5, 0.1], [0.5, 1.1, 0.3], [0.1, 0.3, 0.8]])
        A = np.vstack((np.eye(3), b))
        m, V = A @ mu, A @ S @ A.T
        V[-1, -1] += 1
        for obs in ([1], [], [0, 1]):
            given = obs + [3]
            miss = np.setdiff1d(np.arange(3), obs)
            v = np.array([1., 1.2, 0.9, -0.7])
            K = V[np.ix_(miss, given)] @ np.linalg.inv(V[np.ix_(given, given)])
            mean = m[miss] + K @ (v[given] - m[given])
            cov = V[np.ix_(miss, miss)] - K @ V[np.ix_(given, miss)]
            X = np.tile(v[:3], (60000, 1))
            X[:, miss] = np.nan
            pa7.impute(X, pa7.missing_groups(X), np.full(len(X), v[-1]), b,
                       mu, S, np.random.default_rng(3))
            assert_array_equal(X[:, obs], np.tile(v[obs], (len(X), 1)))
            assert_allclose(X[:, miss].mean(0), mean, atol=0.015)
            assert_allclose(np.atleast_2d(np.cov(X[:, miss].T)), cov, atol=0.015)

    def test_chain(self):
        X, y = pa7.probit_data(*pa7.template_data()[:2])
        orig = X.copy()
        b, z, x = pa7.gibbs(X, y, steps=12)
        assert_array_equal(X, orig)
        self.assertEqual(b.shape, (12, X.shape[1]))
        self.assertEqual(x.shape, (12, np.isnan(X).sum()))
        self.assertTrue(np.all(z * (2*y - 1) > 0))
        self.assertTrue(all(np.isfinite(a).all() for a in (b, z, x)))


if __name__ == "__main__":
    unittest.main()
