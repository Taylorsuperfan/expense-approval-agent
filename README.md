# Expense Approval Agent

A professional expense reimbursement approval agent built with Google Agent Development Kit (ADK). The agent automatically approves small expenses and routes larger expenses to human review through a Human-in-the-Loop workflow.

## Overview

This project implements an intelligent expense approval system that helps companies improve reimbursement efficiency while maintaining proper oversight on high-value expenses. The agent uses a clear threshold-based logic combined with human review for larger amounts.

## Key Features

- Automatic approval for expenses ≤ $1000
- Human-in-the-Loop workflow for expenses > $1000
- Policy checking based on expense amount
- Simple state management for tracking current expense
- Support for human approval and rejection with reasons

## How It Works

The agent follows a structured workflow:

1. **Expense Submission**: User submits an expense with amount, description, and category.
2. **Amount Evaluation**: The agent checks if the amount exceeds the $1000 threshold.
3. **Auto Approval**: If amount ≤ $1000, the expense is automatically approved.
4. **Human Review**: If amount > $1000, the agent initiates a human review request and pauses execution.
5. **Human Decision**: A human reviewer can input `approve` or `reject` (with optional reason) to complete the process.

This design demonstrates reliable Human-in-the-Loop decision making using ADK.

## Test Cases

| Test Case | Amount | Expected Result      | Description                     |
|-----------|--------|----------------------|---------------------------------|
| TC-01     | $50    | AUTO-APPROVED        | Small expense auto-approval     |
| TC-02     | $1000  | AUTO-APPROVED        | Boundary value test             |
| TC-03     | $1500  | REVIEW REQUIRED      | Triggers human review           |
| TC-04     | $1500  | APPROVED             | Human approval flow             |
| TC-05     | $1500  | REJECTED             | Human rejection flow            |

## Test Results

All tests were conducted in Antigravity to verify both automatic approval and Human-in-the-Loop functionality.

### Test Case 1: Small Expense Auto-Approval ($50)

The agent automatically approved the expense as the amount was below the $100 threshold.

![TC-01: Auto Approved](docs/screenshots/tc01_auto_approved.png)

### Test Case 2: Boundary Value Auto-Approval ($1000)

The agent correctly auto-approved the expense when the amount was exactly at the $1000 threshold.

![TC-02: Boundary Auto Approved](docs/screenshots/tc02_boundary_approved.png)

### Test Case 3: Large Expense Triggers Human Review ($1500)

When submitting a $1500 expense, the agent correctly triggered the human review process.

![TC-03: Review Required](docs/screenshots/tc03_review_required.png)

### Test Case 4: Human Approval Flow

After the human reviewer approved the expense, the agent successfully processed the approval.

![TC-04: Human Decision Approved](docs/screenshots/tc04_approved.png)

### Test Case 5: Human Rejection Flow

When the human reviewer rejected the expense with a reason, the agent correctly recorded the rejection.

![TC-05: Human Decision Rejected](docs/screenshots/tc05_rejected.png)

### Summary

| Test Case | Amount  | Final Result     | Human-in-the-Loop | Status |
|-----------|---------|------------------|-------------------|--------|
| TC-01     | $50     | AUTO-APPROVED    | No                | ✅ Pass |
| TC-02     | $1000   | AUTO-APPROVED    | No                | ✅ Pass |
| TC-03     | $1500   | REVIEW REQUIRED  | Yes               | ✅ Pass |
| TC-04     | $1500   | APPROVED         | Yes               | ✅ Pass |
| TC-05     | $1500   | REJECTED         | Yes               | ✅ Pass |

## How to Run

1. Make sure you have the required dependencies installed:
   ```bash
   uv sync
   ```
2. Run the agent using Agents CLI:
```bash
uvx google-agents-cli run --mode adk '{"amount": 1500, "submitter": "Test User", "category": "Client Dinner", "description": "Dinner with new prospects", "date": "2026-06-18"}'
```
**Note**: For human review cases, follow the prompts in the terminal to input approve or reject.

## Tech Stack

- Google Agent Development Kit (ADK) 2.x
- Gemini 2.5 Pro
- Python + Pydantic



## Conclusion
This project successfully demonstrates how to build a practical AI agent with Human-in-the-Loop capabilities using Google ADK. The agent balances automation efficiency with necessary human oversight for higher-risk expenses, which is a key concept in developing reliable agentic systems.