import random
import numpy as np
import matplotlib.pyplot as plt

# Для перевірки
try:
    import scipy.integrate as spi
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False


def f(x: float) -> float:
    return x ** 2


def monte_carlo_integral(f, a: float, b: float, n: int = 200_000) -> float:
    """
    Оцінка інтеграла ∫_a^b f(x) dx методом Монте-Карло
    через середнє значення: (b-a) * mean(f(x_i)), x_i ~ Uniform(a,b)
    """
    s = 0.0
    for _ in range(n):
        x = random.uniform(a, b)
        s += f(x)
    return (b - a) * (s / n)


def plot_function(f, a: float, b: float):
    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = f(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, linewidth=2)

    ix = np.linspace(a, b, 200)
    iy = f(ix)
    ax.fill_between(ix, iy, alpha=0.3)

    ax.axvline(x=a, linestyle="--")
    ax.axvline(x=b, linestyle="--")
    ax.set_title(f"Інтегрування f(x)=x^2 від {a} до {b}")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True)
    plt.show()


def main():
    random.seed(42)

    a, b = 0.0, 2.0
    n = 200_000

    print("=== Monte Carlo integral ===")
    mc = monte_carlo_integral(f, a, b, n=n)
    print(f"Monte-Carlo (n={n}): {mc}")

    # Аналітика для x^2: ∫ x^2 dx = x^3/3 => (b^3 - a^3)/3
    analytic = (b ** 3 - a ** 3) / 3
    print("Analytic:", analytic)
    print("Abs error (MC vs analytic):", abs(mc - analytic))

    if SCIPY_AVAILABLE:
        quad_res, quad_err = spi.quad(f, a, b)
        print("\nSciPy quad:", quad_res)
        print("quad abs error estimate:", quad_err)
        print("Abs error (MC vs quad):", abs(mc - quad_res))
    else:
        print("\nSciPy not installed. To enable quad check:")
        print("python -m pip install scipy")

    # Графік
    plot_function(f, a, b)


if __name__ == "__main__":
    main()
