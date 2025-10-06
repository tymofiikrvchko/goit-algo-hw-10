
from __future__ import annotations
from typing import List, Dict, Optional
import argparse

DEFAULT_COINS = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount: int, coins: Optional[List[int]] = None) -> Dict[int, int]:

    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")
    if amount == 0:
        return {}
    coins = sorted(coins or DEFAULT_COINS, reverse=True)
    result: Dict[int, int] = {}
    rem = amount
    for c in coins:
        if c <= 0:
            continue
        cnt, rem = divmod(rem, c)
        if cnt:
            result[c] = cnt
        if rem == 0:
            break
    if rem != 0:
        # На випадок системи без одиниці або непокритої суми
        raise ValueError(f"Неможливо видати суму {amount} заданими номіналами: {coins}")
    # Відсортуємо за зростанням ключів для стабільного вигляду
    return dict(sorted(result.items()))
    
def find_min_coins(amount: int, coins: Optional[List[int]] = None) -> Dict[int, int]:
    """ДП по сумі: мінімальна кількість монет до кожної суми від 0 до amount.
    Повертає словник {номінал: кількість}. Час: O(k*S), пам'ять O(S)."""
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")
    if amount == 0:
        return {}
    coins = sorted(coins or DEFAULT_COINS)
    if not coins or coins[0] <= 0:
        raise ValueError("Список монет має містити додатні номінали")
    INF = 10**18
    # dp[s] = мін. кількість монет для s; last[s] = останній номінал
    dp = [0] + [INF]*amount
    last = [-1]*(amount+1)
    for s in range(1, amount+1):
        best_cnt = INF; best_coin = -1
        for c in coins:
            if c > s: 
                break
            if dp[s-c] + 1 < best_cnt:
                best_cnt = dp[s-c] + 1
                best_coin = c
        dp[s] = best_cnt
        last[s] = best_coin
    if dp[amount] >= INF:
        raise ValueError(f"Неможливо видати суму {amount} заданими номіналами: {coins}")
    # відновлюємо відповідь
    res: Dict[int, int] = {}
    cur = amount
    while cur > 0:
        c = last[cur]
        if c == -1:
            raise RuntimeError("Відновлення рішення не вдалося")
        res[c] = res.get(c, 0) + 1
        cur -= c
    return dict(sorted(res.items()))

def main():
    ap = argparse.ArgumentParser(description="Завдання 1: розбиття суми на монети")
    ap.add_argument("--amount", type=int, default=113, help="Сума для видачі решти")
    args = ap.parse_args()
    greedy = find_coins_greedy(args.amount)
    dp = find_min_coins(args.amount)
    print(f"Сума: {args.amount}")
    print("Жадібний:", greedy)
    print("Динам. програмування:", dp)

if __name__ == "__main__":
    main()
