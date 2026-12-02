
def validate_invoice(invoice, trusted_vendors, previous_invoices):

    findings = []

    invoice_number = invoice.get("invoice_number", "").strip()
    supplier = invoice.get("supplier", "").strip()
    bank_account = invoice.get("bank_account", "").strip()
    amount = invoice.get("amount")

    # Check required information
    if not invoice_number:
        findings.append("Invoice number is missing.")

    if not supplier:
        findings.append("Supplier name is missing.")

    if not bank_account:
        findings.append("Bank account information is missing.")

    if amount is None:
        findings.append("Invoice amount is missing.")

    # Check amount
    try:
        amount = float(amount)
        if amount <= 0:
            findings.append("Invoice amount must be positive.")
    except (TypeError, ValueError):
        amount = None
        if invoice.get("amount") is not None:
            findings.append("Invoice amount is invalid.")

    # Check duplicate invoice
    if invoice_number in previous_invoices:
        findings.append("Duplicate invoice number detected.")

    # Check trusted supplier
    vendor = trusted_vendors.get(supplier.lower())

    if not vendor:
        findings.append("Supplier is not in the trusted vendor list.")

    else:
        if bank_account != vendor["bank_account"]:
            findings.append(
                "Bank account does not match trusted supplier records."
            )

        if amount is not None and amount > vendor["max_amount"]:
            findings.append(
                "Invoice amount exceeds the configured supplier limit."
            )

    if not findings:
        findings.append(
            "No issues found in the configured invoice checks."
        )

    return findings
