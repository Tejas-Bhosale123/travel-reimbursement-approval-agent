import json


class LimitChecker:

    def __init__(self, limit_file="data/limits.json"):

        with open(limit_file, "r") as f:
            self.limits = json.load(f)

    def check(self, claim):

        category = claim["category"]

        amount = claim["amount"]

        allowed = self.limits.get(category)

        if allowed is None:

            return {
                "approved_amount": 0,
                "deduction": amount,
                "status": "Unknown Category",
            }

        if amount <= allowed:

            return {
                "approved_amount": amount,
                "deduction": 0,
                "status": "Within Limit",
            }

        return {
            "approved_amount": allowed,
            "deduction": amount - allowed,
            "status": "Exceeded Limit",
        }