# ruff: noqa
from google.adk.agents import LlmAgent
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.tools.tool_context import ToolContext


# ==================== Tool Functions ====================

def submit_expense(amount: float, description: str, category: str = "Other", tool_context: ToolContext = None) -> dict:
    """
    Submit an expense reimbursement request.
    
    Rules:
    - Amount must be greater than zero.
    - Prevents duplicate submissions while another expense is still pending human review.
    - Expenses ≤ $1000 are auto-approved.
    - Expenses > $1000 require human review.
    """
    if amount <= 0:
        return {
            "status": "rejected",
            "expense_id": None,
            "message": "Invalid amount. Expense amount must be greater than zero.",
            "requires_human": False
        }

    # Prevent duplicate submission if there is already a pending expense
    if tool_context and tool_context.state.get("current_expense_id"):
        current_status = tool_context.state.get("current_status", "")
        if current_status == "pending_human_review":
            return {
                "status": "rejected",
                "expense_id": tool_context.state.get("current_expense_id"),
                "message": "A previous expense is still pending human review. Please complete the current review before submitting a new one.",
                "requires_human": False
            }

    expense_id = f"EXP-{int(amount * 100)}"

    if tool_context:
        tool_context.state["current_expense_id"] = expense_id
        tool_context.state["current_amount"] = amount
        tool_context.state["current_description"] = description
        tool_context.state["current_status"] = "pending_human_review" if amount > 1000 else "auto_approved"

    if amount > 1000:
        return {
            "status": "pending_human_review",
            "expense_id": expense_id,
            "message": f"Expense submitted (Amount: ${amount}). Since the amount exceeds $1000, it has entered the human review process.",
            "requires_human": True
        }
    else:
        return {
            "status": "auto_approved",
            "expense_id": expense_id,
            "message": f"Expense auto-approved (Amount: ${amount}, Category: {category}).",
            "requires_human": False
        }


def check_policy(amount: float) -> str:
    """Check the reimbursement policy based on the expense amount."""
    if amount > 5000:
        return "Expenses over $5000 require approval from the Finance Director and supporting documentation."
    elif amount > 1000:
        return "Expenses over $1000 require approval from the department manager."
    else:
        return "Expenses of $1000 or below can be submitted directly and will be auto-approved."


def request_human_review(tool_context: ToolContext = None) -> str:
    """Initiate a request for human review."""
    expense_id = tool_context.state.get("current_expense_id", "Unknown") if tool_context else "Unknown"
    amount = tool_context.state.get("current_amount", 0) if tool_context else 0
    description = tool_context.state.get("current_description", "") if tool_context else ""

    return (
        f"Human review request has been initiated.\n"
        f"Expense ID: {expense_id}\n"
        f"Amount: ${amount}\n"
        f"Description: {description}"
    )


def get_expense_status(tool_context: ToolContext = None) -> str:
    """Get the current status of the expense being processed."""
    expense_id = tool_context.state.get("current_expense_id", "Unknown") if tool_context else "Unknown"
    return f"Expense {expense_id} is currently waiting for human review."


def process_human_decision(decision: str, reason: str = "", tool_context: ToolContext = None) -> str:
    """Process the human review decision."""
    expense_id = tool_context.state.get("current_expense_id", "Unknown") if tool_context else "Unknown"

    if decision.lower() == "approve":
        return f"Expense {expense_id} has been approved after human review."
    elif decision.lower() == "reject":
        return f"Expense {expense_id} has been rejected. Reason: {reason}"
    else:
        return f"Expense {expense_id} requires additional information. Reason: {reason}"


# ==================== Agent Definition ====================

root_agent = LlmAgent(
    name="root_agent",
    model=Gemini(model="gemini-2.5-pro"),
    instruction="""
You are a professional corporate expense reimbursement assistant.

Core Rules:
- Expenses must have a positive amount.
- Expenses ≤ $1000 can be auto-approved.
- Expenses > $1000 must go through the human review process.
- Do not allow new submissions while another expense is still pending human review.
- When human review is required, use the request_human_review tool.
- After receiving a human decision, use process_human_decision to record the result.
- Always respond in a professional and clear manner.
""",
    tools=[
        submit_expense,
        check_policy,
        request_human_review,
        get_expense_status,
        process_human_decision,
    ],
)

app = App(root_agent=root_agent, name="app")