"""
AxelrodAlpha — Round 0 baseline trader.

Usage:
    prosperity4btest algorithms/trader.py 0            # all days in round 0
    prosperity4btest algorithms/trader.py 0-0          # round 0, day 0 only
    prosperity4btest algorithms/trader.py 0 --merge-pnl --out backtests/run1.log
"""

from datamodel import OrderDepth, TradingState, Order
from typing import List


class Trader:
    """
    Baseline trader — place orders here.

    `run` is called once per timestamp. Return:
        result      : dict[symbol, List[Order]]   — orders to submit
        conversions : int                          — conversion requests
        traderData  : str                          — serialised state (passed
                                                     back next tick)
    """

    def run(self, state: TradingState):
        result: dict[str, List[Order]] = {}

        for product, order_depth in state.order_depths.items():
            orders: List[Order] = []

            # ----------------------------------------------------------------
            # TODO: implement strategy for each product
            # ----------------------------------------------------------------
            # Example: naive mid-price market-make
            # best_ask = min(order_depth.sell_orders)
            # best_bid = max(order_depth.buy_orders)
            # mid = (best_ask + best_bid) / 2
            # ...

            result[product] = orders

        traderData = ""   # serialise state here if needed across ticks
        conversions = 0
        return result, conversions, traderData
