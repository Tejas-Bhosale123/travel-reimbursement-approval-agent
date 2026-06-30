class OutputValidator:

    REQUIRED_FIELDS = [
        "decision",
        "approved_amount",
        "deductions",
        "missing_documents",
        "policy_reference",
        "confidence",
        "reason",
    ]

    def validate(self, result):

        missing = []

        for field in self.REQUIRED_FIELDS:

            if field not in result:

                missing.append(field)

        if missing:

            return False, missing

        if result["confidence"] < 0 or result["confidence"] > 1:

            return False, ["confidence should be between 0 and 1"]

        return True, []