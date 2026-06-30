import json

from langchain_openai import ChatOpenAI

from agent.prompt import prompt
from agent.output_parser import ReimbursementOutput

from tools.policy_lookup import lookup_policy
from tools.receipt_checker import check_receipts
from tools.limit_checker import check_limits
from tools.duplicate_checker import check_duplicate
from tools.approval_checker import approval_required


class TravelReimbursementAgent:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )

        self.structured_llm = self.llm.with_structured_output(
            ReimbursementOutput
        )

    def run(self, claim: dict):

        ###########################################################
        # TOOL 1
        ###########################################################

        policy = lookup_policy(claim)

        ###########################################################
        # TOOL 2
        ###########################################################

        receipt_result = check_receipts(claim)

        ###########################################################
        # TOOL 3
        ###########################################################

        limit_result = check_limits(claim)

        ###########################################################
        # TOOL 4
        ###########################################################

        duplicate_result = check_duplicate(claim)

        ###########################################################
        # TOOL 5
        ###########################################################

        approval_result = approval_required(claim)

        tool_results = {

            "receipt_checker": receipt_result,

            "limit_checker": limit_result,

            "duplicate_checker": duplicate_result,

            "approval_checker": approval_result

        }

        chain = prompt | self.structured_llm

        response = chain.invoke(

            {

                "claim": json.dumps(claim, indent=4),

                "policy": policy,

                "tool_results": json.dumps(
                    tool_results,
                    indent=4
                )

            }

        )

        return response