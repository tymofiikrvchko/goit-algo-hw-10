
from __future__ import annotations
import argparse, time, random, statistics
from coins import find_coins_greedy, find_min_coins, DEFAULT_COINS

def time_func(fn, amounts, repeat=3):
    times = []
    for _ in range(repeat):
        t0 = time.perf_counter()
        for a in amounts:
            fn(a, DEFAULT_COINS)
        times.append(time.perf_counter() - t0)
    return statistics.mean(times)

def main():
    ap = argparse.ArgumentParser(description="Бенчмарк greedy vs DP")
    ap.add_argument("--max_amount", type=int, default=200000)
    ap.add_argument("--n_samples", type=int, default=500)
    ap.add_argument("--repeat", type=int, default=3)
    args = ap.parse_args()

    rng = random.Random(123)
    amounts = [rng.randint(1, args.max_amount) for _ in range(args.n_samples)]

    t_greedy = time_func(find_coins_greedy, amounts, args.repeat)
    # DP на дуже великих сумах може бути повільним, обмежимося меншими
    amounts_small = [rng.randint(1, min(20000, args.max_amount)) for _ in range(min(300, args.n_samples))]
    t_dp = time_func(find_min_coins, amounts_small, args.repeat)

    print(f"Greedy: {len(amounts)} сум до {args.max_amount} -> {t_greedy:.4f} c")
    print(f"DP: {len(amounts_small)} сум до {min(20000, args.max_amount)} -> {t_dp:.4f} c")
    print("Спостереження: Greedy працює значно швидше на великих сумах, DP масштабується як O(k*S).")

if __name__ == "__main__":
    main()
