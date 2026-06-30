import json


class ReceiptChecker:

    def __init__(self, receipt_file="data/receipts.json"):

        with open(receipt_file, "r") as f:
            self.receipts = json.load(f)

    def check(self, claim):

        receipt_id = claim.get("receipt_id")

        if receipt_id is None:
            return False, "Receipt Missing"

        for receipt in self.receipts:

            if receipt["receipt_id"] == receipt_id:

                if not receipt["attached"]:
                    return False, "Receipt not attached"

                if receipt["amount"] != claim["amount"]:
                    return False, "Receipt amount mismatch"

                return True, "Receipt Verified"

        return False, "Receipt Not Found"