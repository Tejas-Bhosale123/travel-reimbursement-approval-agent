# Travel Reimbursement Approval Agent

## Overview

The **Travel Reimbursement Approval Agent** is an AI-powered prototype that automates the evaluation of employee travel reimbursement claims using **GenAI**, **Retrieval-Augmented Generation (RAG)**, and **tool-based validation**.

The agent accepts reimbursement claims, retrieves relevant company travel policies, validates receipts and claim limits using multiple tools, and returns a structured reimbursement decision.

This project was developed as part of the **AI Developer Assignment – Travel Reimbursement Approval Agent**.

---

# Features

- Accepts reimbursement claims in JSON format
- Retrieves relevant travel policy using RAG (ChromaDB)
- Uses multiple validation tools
    - Policy Lookup
    - Receipt Completeness Check
    - Expense Limit Checker
    - Duplicate Claim Detection
    - Approval Threshold Checker
    - Output Validator
- AI-based reasoning using an LLM
- Returns structured JSON output
- Handles ambiguous cases using **Manual Review**
- Provides policy references and confidence score

---

# Project Structure

```
Travel-Reimbursement-Agent/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── policy.txt
│   ├── limits.json
│   ├── approval_matrix.json
│   ├── sample_claims.json
│   └── receipts.json
│
├── agent/
│   ├── reimbursement_agent.py
│   ├── prompt.py
│   └── output_parser.py
│
├── tools/
│   ├── policy_lookup.py
│   ├── receipt_checker.py
│   ├── limit_checker.py
│   ├── duplicate_checker.py
│   ├── approval_checker.py
│   └── validator.py
│
├── rag/
│   ├── ingest.py
│   └── retriever.py
│
├── models/
│   └── schemas.py
│
├── outputs/
│
└── screenshots/
```

---

# Technologies Used

- Python
- LangChain
- OpenAI GPT
- ChromaDB
- Sentence Transformers
- FastAPI
- Pydantic

---

# Agent Workflow

```
Claim Submission
        │
        ▼
Policy Retrieval (RAG)
        │
        ▼
Policy Lookup Tool
        │
        ▼
Receipt Validation
        │
        ▼
Expense Limit Check
        │
        ▼
Duplicate Claim Check
        │
        ▼
Approval Threshold Check
        │
        ▼
LLM Decision Making
        │
        ▼
Output Validation
        │
        ▼
Structured JSON Response
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>

cd Travel-Reimbursement-Agent
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

```
OPENAI_API_KEY=your_api_key_here
```

---

# Build the Vector Database

Before running the agent, ingest the travel policy into the vector database.

```bash
python rag/ingest.py
```

This creates the Chroma vector database used for policy retrieval.

---

# Run the Application

```bash
python app.py
```

---

# Sample Input

```json
{
  "employee_id": "EMP101",
  "claim_id": "CLM001",
  "category": "Hotel",
  "amount": 6500,
  "receipt_id": "R101",
  "travel_days": 2
}
```

---

# Sample Output

```json
{
    "decision":"Partially Approve",
    "approved_amount":5000,
    "deductions":1500,
    "missing_documents":[],
    "policy_reference":[
        "Hotel reimbursement is limited to ₹5000/night."
    ],
    "confidence":0.96,
    "reason":"Claim exceeds hotel reimbursement limit."
}
```

---

# Tools Used by the Agent

## Policy Lookup Tool

Retrieves the relevant travel policy section based on the expense category.

---

## Receipt Checker

Validates

- Receipt availability
- Attachment status
- Vendor information
- Amount consistency

---

## Expense Limit Checker

Checks whether the claimed amount exceeds the allowed reimbursement limit.

---

## Duplicate Claim Detector

Checks if the same reimbursement has already been submitted.

---

## Approval Threshold Checker

Determines whether manager or finance approval is required based on claim amount.

---

## Output Validator

Ensures the generated response conforms to the expected JSON schema.

---

# Decision Types

The agent returns one of the following decisions:

- Approve
- Partially Approve
- Reject
- Manual Review

---

# Design Choices

- ChromaDB is used for lightweight vector storage.
- LangChain orchestrates tool execution and LLM reasoning.
- RAG ensures policy-grounded responses and minimizes hallucinations.
- Modular architecture simplifies future enhancements.
- Pydantic enforces structured outputs.
- Manual Review prevents unreliable automatic decisions in uncertain scenarios.

---

# Assumptions

- Mock travel policies are used.
- Receipt metadata is available.
- Claims are submitted in JSON format.
- Currency is Indian Rupees (INR).
- Employee identity verification is out of scope.

---

# Limitations

- Uses mock data only.
- No OCR extraction from receipt images.
- No authentication or authorization.
- Duplicate detection is based on sample records.
- Does not integrate with enterprise ERP systems.

---

# Future Improvements

- OCR-based receipt extraction
- PDF and image receipt processing
- Email approval workflow
- Manager approval dashboard
- Multi-policy support
- Web-based user interface
- Integration with SAP/Oracle ERP
- Audit trail visualization
- Unit and integration testing
- Deployment using Docker and cloud services

---

# Assignment Requirements Covered

| Requirement | Status |
|------------|--------|
| Claim Intake | ✅ |
| Context Grounding (RAG) | ✅ |
| Multiple Tool Usage | ✅ |
| Agentic Workflow | ✅ |
| Structured JSON Output | ✅ |
| Manual Review Handling | ✅ |
| Policy References | ✅ |
| Confidence Score | ✅ |
| Runnable Prototype | ✅ |

---

# Author

**Tejas Bhosale**

AI/ML Developer

Specialization:
- Generative AI
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- LangChain
- AI Agents
- Machine Learning