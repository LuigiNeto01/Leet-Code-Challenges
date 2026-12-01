from __future__ import annotations
import threading
from typing import Callable

class ZeroEvenOdd:
    def __init__(self, n: int):
        self.n = n
        self.cur = 1                 # next integer to print (1 .. n)
        self.turn = 0                # 0 = zero, 1 = odd, 2 = even
        self.done = False            # signals that all numbers have been printed
        self.lock = threading.Lock()
        self.cond = threading.Condition(self.lock)

    # printNumber(x) outputs "x", where x is an integer.
    def zero(self, printNumber: Callable[[int], None]) -> None:
        # zero will be called exactly n times
        for _ in range(self.n):
            with self.cond:
                # wait until it's zero's turn and work is not finished
                while self.turn != 0 and not self.done:
                    self.cond.wait()
                if self.done:          # safety check, should not happen
                    return
                printNumber(0)
                # decide which number should be printed next
                if self.cur % 2 == 1:
                    self.turn = 1      # odd
                else:
                    self.turn = 2      # even
                self.cond.notify_all()

    def even(self, printNumber: Callable[[int], None]) -> None:
        while True:
            with self.cond:
                # wait until it's even's turn and there is still a number to print
                while self.turn != 2 and not self.done:
                    self.cond.wait()
                if self.done:          # all numbers printed, exit
                    return
                # print the current even number
                printNumber(self.cur)
                self.cur += 1
                self.turn = 0          # back to zero
                if self.cur > self.n:  # finished all numbers
                    self.done = True
                    self.cond.notify_all()
                    return
                self.cond.notify_all()

    def odd(self, printNumber: Callable[[int], None]) -> None:
        while True:
            with self.cond:
                # wait until it's odd's turn and there is still a number to print
                while self.turn != 1 and not self.done:
                    self.cond.wait()
                if self.done:          # all numbers printed, exit
                    return
                # print the current odd number
                printNumber(self.cur)
                self.cur += 1
                self.turn = 0          # back to zero
                if self.cur > self.n:  # finished all numbers
                    self.done = True
                    self.cond.notify_all()
                    return
                self.cond.notify_all()