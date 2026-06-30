import json


class ApprovalChecker:

    def __init__(self, matrix_file="data/approval_matrix.json"):

        with open(matrix_file) as f:
            self.matrix = json.load(f)

    def check(self, amount):

        thresholds = sorted(
            [(int(k), v) for k, v in self.matrix.items()],
            key=lambda x: x[0]
        )

        for limit, approver in thresholds:

            if amount <= limit:

                return {
                    "manual": False,
                    "approver": approver,
                }

        return {
            "manual": True,
            "approver": "Director Approval Required",
        }