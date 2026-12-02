
from audit_logger import log_action


def request_approval(action, risk_level):

    print("\n===== HUMAN APPROVAL REQUIRED =====")
    print("Action:", action)
    print("Risk Level:", risk_level)

    approval = input(
        "Approve this action? (yes/no): "
    ).strip().lower()

    if approval == "yes":

        log_action(
            "APPROVED",
            action
        )

        return True

    log_action(
        "REJECTED",
        action
    )

    return False
