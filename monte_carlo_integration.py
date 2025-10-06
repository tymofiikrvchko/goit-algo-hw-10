
from __future__ import annotations
import argparse, math, random
from typing import Callable, Tuple, Optional

try:
    import numpy as np
    import matplotlib.pyplot as plt
except Exception:
    np = None
    plt = None

# Функцію можна змінити на власний розсуд
def f(x: float) -> float:
    return x**2

def analytic_integral_f(a: float, b: float) -> float:
    # ∫ x^2 dx = x^3/3
    return (b**3 - a**3)/3.0

def monte_carlo_integrate(func: Callable[[float], float], a: float, b: float, n: int, seed: Optional[int]=None) -> Tuple[float, float]:
    """Оцінює ∫_a^b f(x) dx як (b-a) * mean(f(U(a,b))). Також повертає стандартну похибку (SE)."""
    rng = random.Random(seed)
    vals = []
    for _ in range(n):
        x = a + (b - a) * rng.random()
        vals.append(func(x))
    mean = sum(vals) / n
    # Оцінимо стандартну похибку через дисперсію вибірки
    var = sum((v - mean)**2 for v in vals) / (n - 1) if n > 1 else 0.0
    se = math.sqrt(var / n) * abs(b - a)
    estimate = mean * (b - a)
    return estimate, se

def try_quad(func: Callable[[float], float], a: float, b: float) -> Tuple[Optional[float], Optional[float]]:
    """Пробує використати SciPy quad; якщо недоступний — повертає (None, None)."""
    try:
        import scipy.integrate as spi
        res, err = spi.quad(func, a, b)
        return res, err
    except Exception:
        return None, None

def plot_function(func: Callable[[float], float], a: float, b: float, save: Optional[str]=None, show: bool=False) -> None:
    if np is None or plt is None:
        print("Попередження: numpy/matplotlib недоступні — графік не буде побудовано.")
        return
    xs = np.linspace(a - 0.5*(b-a), b + 0.5*(b-a), 400)
    ys = np.vectorize(func)(xs)
    plt.figure(figsize=(6, 4))
    plt.plot(xs, ys, linewidth=2)
    # Заповнити область під кривою на [a,b]
    ix = np.linspace(a, b, 200)
    iy = np.vectorize(func)(ix)
    plt.fill_between(ix, iy, alpha=0.3)
    plt.axvline(x=a, linestyle='--')
    plt.axvline(x=b, linestyle='--')
    plt.xlabel('x'); plt.ylabel('f(x)')
    plt.title(f'Інтегрування f(x) на [{a}, {b}]')
    plt.grid(True)
    if save:
        plt.savefig(save, bbox_inches="tight", dpi=150)
        print(f"Збережено графік: {save}")
    if show:
        plt.show()
    plt.close()

def main():
    ap = argparse.ArgumentParser(description="Завдання 2: Інтеграл методом Монте-Карло")
    ap.add_argument("--a", type=float, default=0.0)
    ap.add_argument("--b", type=float, default=2.0)
    ap.add_argument("--n", type=int, default=100_000, help="Кількість випадкових точок")
    ap.add_argument("--seed", type=int, default=42, help="Фіксований seed для відтворюваності")
    ap.add_argument("--save", type=str, default="integration_f_x2.png", help="PNG-файл графіка")
    ap.add_argument("--show", action="store_true", help="Показати вікно з графіком")
    args = ap.parse_args()

    a, b, n, seed = args.a, args.b, args.n, args.seed
    # Побудуємо графік
    plot_function(f, a, b, save=args.save, show=args.show)

    # Оцінка Монте-Карло
    est, se = monte_carlo_integrate(f, a, b, n, seed)
    ci95 = (est - 1.96*se, est + 1.96*se)

    # Аналітичне значення і SciPy quad
    ana = analytic_integral_f(a, b)
    quad_val, quad_err = try_quad(f, a, b)

    print(f"f(x)=x^2, інтеграл на [{a}, {b}]")
    print(f"Монте-Карло (n={n}, seed={seed}): {est:.8f}")
    print(f"  Стандартна похибка (SE): {se:.8f}")
    print(f"  95% ДІ: [{ci95[0]:.8f}, {ci95[1]:.8f}]")
    print(f"Аналітично: {ana:.8f}")
    if quad_val is not None:
        print(f"SciPy quad: {quad_val:.8f} (похибка ~ {quad_err:.2e})")
    else:
        print("SciPy quad: недоступно у середовищі виконання")
    print(f"Абс. похибка (MC vs аналітично): {abs(est - ana):.8f}")

if __name__ == "__main__":
    main()
