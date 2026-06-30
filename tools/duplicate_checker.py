import json
import os


class DuplicateChecker:

    def __init__(self, history_file="data/processed_claims.json"):

        self.history_file = history_file

        if not os.path.exists(history_file):

            with open(history_file, "w") as f:
                json.dump([], f)

    def check(self, claim):

        with open(self.history_file) as f:
            history = json.load(f)

        claim_id = claim["claim_id"]

        if claim_id in history:

            return True

        history.append(claim_id)

        with open(self.history_file, "w") as f:
            json.dump(history, f, indent=4)

        return False