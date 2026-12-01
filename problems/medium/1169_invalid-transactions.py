from typing import List

class Solution:
    def invalidTransactions(self, transactions: List[str]) -> List[str]:
        n = len(transactions)
        # Parse each transaction into a tuple: (original_string, name, time, amount, city)
        parsed = []
        for t in transactions:
            parts = t.split(',')
            name = parts[0]
            time = int(parts[1])
            amount = int(parts[2])
            city = parts[3]
            parsed.append((t, name, time, amount, city))

        # Mark invalid transactions
        invalid = [False] * n

        # Rule 1: amount exceeds $1000
        for i in range(n):
            if parsed[i][3] > 1000:
                invalid[i] = True

        # Rule 2: same name, within 60 minutes, different city
        # Check all pairs (n <= 1000, O(n^2) is acceptable)
        for i in range(n):
            _, name_i, time_i, _, city_i = parsed[i]
            for j in range(i + 1, n):
                _, name_j, time_j, _, city_j = parsed[j]
                if name_i == name_j and abs(time_i - time_j) <= 60 and city_i != city_j:
                    invalid[i] = True
                    invalid[j] = True

        # Collect the original strings of invalid transactions
        return [parsed[i][0] for i in range(n) if invalid[i]]