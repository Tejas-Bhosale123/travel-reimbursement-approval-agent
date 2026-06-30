import json
import argparse
from pathlib import Path

from agent.reimbursement_agent import TravelReimbursementAgent


def load_claims(file_path):
    """
    Load reimbursement claims from JSON file.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def print_result(result):
    """
    Pretty print the decision JSON.
    """
    print("\n" + "=" * 60)
    print("TRAVEL REIMBURSEMENT DECISION")
    print("=" * 60)

    print(json.dumps(result, indent=4))

    print("=" * 60 + "\n")


def process_all_claims(agent, claims):
    """
    Evaluate every claim in sample_claims.json
    """
    for claim in claims:
        print(f"\nProcessing Claim ID : {claim['claim_id']}")
        result = agent.evaluate_claim(claim)
        print_result(result)


def process_single_claim(agent, claims, claim_id):
    """
    Evaluate only one claim.
    """
    for claim in claims:

        if claim["claim_id"] == claim_id:

            result = agent.evaluate_claim(claim)

            print_result(result)

            return

    print(f"\nClaim '{claim_id}' not found.")


def main():

    parser = argparse.ArgumentParser(
        description="Travel Reimbursement Approval Agent"
    )

    parser.add_argument(
        "--claim",
        help="Claim ID to evaluate (Example: C001)"
    )

    args = parser.parse_args()

    data_file = Path("data/sample_claims.json")

    claims = load_claims(data_file)

    agent = TravelReimbursementAgent()

    if args.claim:
        process_single_claim(
            agent,
            claims,
            args.claim
        )
    else:
        process_all_claims(
            agent,
            claims
        )


if __name__ == "__main__":
    main()