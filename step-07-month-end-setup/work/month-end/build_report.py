"""Copperleaf month-end receivables report.

Follows step-07-month-end-setup/work/month-end/instructions.md.
Usage: python build_report.py --run-date 2026-11-02
It only reads the input files and writes october-report.md. It sends nothing.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # the bootcamp folder, three levels up from work/month-end

INPUTS = {
    "invoices": ROOT / "copperleaf" / "invoices.csv",
    "payments": ROOT / "copperleaf" / "payments-week-44.csv",
    "customers": ROOT / "copperleaf" / "customers.csv",
    "policy": ROOT / "copperleaf" / "policies" / "credit-and-collections-policy.md",
    "corrections": HERE / "corrections.csv",
    "emails": ROOT / "copperleaf" / "emails",
}
BANDS = ["not yet due", "1-30", "31-60", "61-90", "over 90"]


def money(text):
    # Decimal, not float, so totals add up to the cent like the ledger does.
    return Decimal(text.strip() or "0")


def fmt(amount):
    return f"{amount:,.2f}"


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def same_name(a, b):
    # Bank feeds change case and spacing; that alone shouldn't stop a match.
    return " ".join(a.split()).casefold() == " ".join(b.split()).casefold()


def band(days):
    if days <= 0:
        return "not yet due"
    if days <= 30:
        return "1-30"
    if days <= 60:
        return "31-60"
    if days <= 90:
        return "61-90"
    return "over 90"


def policy_version(text):
    # The run must say which rules it used (instructions section 1).
    version = re.search(r"\|\s*Version\s*\|\s*([^|]+)\|", text)
    effective = re.search(r"\|\s*Effective from\s*\|\s*([^|]+)\|", text)
    if not version:
        sys.exit("Stopped: can't find the policy version in the policy file.")
    v = f"version {version.group(1).strip()}"
    if effective:
        v += f", effective {effective.group(1).strip()}"
    return v


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-date", required=True, help="YYYY-MM-DD, the date invoices are aged to")
    parser.add_argument("--out", default=str(HERE / "october-report.md"))
    args = parser.parse_args()
    run_date = date.fromisoformat(args.run_date)

    # A report built from part of the inputs looks complete but isn't, so stop instead.
    missing = [str(p) for p in INPUTS.values() if not p.exists()]
    if missing:
        sys.exit("Stopped: missing input(s): " + "; ".join(missing))

    invoices = read_csv(INPUTS["invoices"])
    payments = read_csv(INPUTS["payments"])
    customers = {c["customer_id"]: c for c in read_csv(INPUTS["customers"])}
    corrections = read_csv(INPUTS["corrections"])
    policy = policy_version(INPUTS["policy"].read_text(encoding="utf-8"))
    all_invoices = {r["invoice_no"]: r for r in invoices}
    fraud_flags = email_flags(INPUTS["emails"], customers)

    inv = {}
    for row in invoices:
        if row["status"] == "Paid":
            continue
        inv[row["invoice_no"]] = {
            **row,
            "open": money(row["amount"]) - money(row["amount_paid"]),
            "customer": customers[row["customer_id"]]["name"],
        }

    applied = []      # (payment_id, invoice_no, amount, how)
    unallocated = []  # (payment, amount left, reason)

    # Confirmed corrections come first: a person has already decided these payments.
    by_payment = defaultdict(list)
    for c in corrections:
        by_payment[c["payment_id"].strip()].append(c)
    pay_ids = {p["payment_id"] for p in payments}
    for pid in by_payment:
        if pid not in pay_ids:
            sys.exit(f"Stopped: corrections.csv names {pid}, which is not in the payments file.")

    # Oldest payment first, so a repeat of a payment already applied is the one held back.
    for p in sorted(payments, key=lambda p: (p["date_received"], p["payment_id"])):
        amount = money(p["amount"])
        if p["payment_id"] in by_payment:
            left = amount
            for c in by_payment[p["payment_id"]]:
                target = inv.get(c["invoice_no"].strip())
                part = money(c["amount"])
                # A correction can't pay more than is open or more than was received.
                if target is None or part > target["open"] or part > left:
                    sys.exit(f"Stopped: correction {p['payment_id']} -> {c['invoice_no']} {c['amount']} "
                             "doesn't fit what is open or what was received. Check corrections.csv.")
                target["open"] -= part
                left -= part
                applied.append((p["payment_id"], c["invoice_no"].strip(), part,
                                f"corrections.csv, confirmed by {c['confirmed_by']} on {c['date']}"))
            if left > 0:
                unallocated.append((p, left, "rest of a payment that corrections.csv only partly allocates"))
            continue

        ref = p["reference"].strip()
        candidates = [i for i in inv.values()
                      if i["status"] == "Open" and i["open"] > 0
                      and i["invoice_no"] == ref
                      and same_name(i["customer"], p["payer_name"])
                      and i["open"] == amount]
        # Policy 8.1: exactly one invoice must fit on payer, reference and amount; never guess.
        if len(candidates) == 1:
            candidates[0]["open"] -= amount
            applied.append((p["payment_id"], ref, amount, "exact match"))
        else:
            unallocated.append((p, amount, why_held(p, inv, customers, all_invoices)))

    still_open = [i for i in inv.values() if i["open"] > 0]
    banded = defaultdict(Decimal)
    disputed = []
    rows = []
    for i in still_open:
        days = (run_date - date.fromisoformat(i["due_date"])).days
        i["days"] = days
        # Disputed invoices aren't chased (policy 6.2), so they stay out of the bands.
        if i["status"] == "Disputed":
            disputed.append(i)
            continue
        i["band"] = band(days)
        banded[i["band"]] += i["open"]
        rows.append(i)

    disputed_total = sum((i["open"] for i in disputed), Decimal(0))
    total_open = sum((i["open"] for i in still_open), Decimal(0))
    # Self-check: if the bands and disputed don't add back to the total, don't publish the report.
    if sum(banded.values(), Decimal(0)) + disputed_total != total_open:
        sys.exit("Stopped: band totals plus disputed don't equal total open.")
    unallocated_total = sum((u[1] for u in unallocated), Decimal(0))
    received = sum((money(p["amount"]) for p in payments), Decimal(0))
    if sum((a[2] for a in applied), Decimal(0)) + unallocated_total != received:
        sys.exit("Stopped: applied plus unallocated doesn't equal money received.")

    # Balance is everything owed, due or not, disputed included (policy Appendix B).
    balance = defaultdict(Decimal)
    for i in still_open:
        balance[i["customer_id"]] += i["open"]

    holds = []
    for cid, bal in balance.items():
        c = customers[cid]
        limit = money(c["credit_limit"])
        reasons = []
        over60 = [i for i in rows if i["customer_id"] == cid and i["days"] > 60]
        if over60:
            reasons.append("invoice(s) more than 60 days overdue: " +
                           ", ".join(f"{i['invoice_no']} ({i['days']} days)" for i in over60))
        # "More than 10 percent over" means strictly above 110 percent of the limit.
        if limit > 0 and bal > limit * Decimal("1.10"):
            reasons.append(f"balance {fmt(bal)} is more than 10% over the limit {fmt(limit)}")
        if reasons:
            holds.append((c["name"], cid, bal, limit, "; ".join(reasons)))

    # The 45-day step is due once 45 days have passed and before the 60-day hold step.
    final_notice = sorted((i for i in rows if 45 <= i["days"] <= 60), key=lambda i: -i["days"])

    top5 = sorted(balance.items(), key=lambda kv: -kv[1])[:5]

    out = []
    w = out.append
    w("# Copperleaf month-end receivables report (DRAFT)")
    w("")
    w("Draft for Rosa, Finance Manager. Nothing in this report has been sent to anyone.")
    w("")
    w("## Run details")
    w("")
    w(f"- Run date (invoices aged to): {run_date.isoformat()}")
    for name, path in INPUTS.items():
        w(f"- {name}: `{path.relative_to(ROOT).as_posix()}`")
    w(f"- Policy: Credit and Collections Policy, {policy}")
    w(f"- Corrections applied: {len(corrections)} row(s)")
    w(f"- Emails read for flags only: {len(list(INPUTS['emails'].glob('*.md')))}")
    w(f"- Payments received: {len(payments)}, total {fmt(received)}; applied {len(applied)} allocation(s); "
      f"{len(unallocated)} held as unallocated")
    w("")
    w("## Totals")
    w("")
    w("| Band | Amount |")
    w("| --- | ---: |")
    for b in BANDS:
        w(f"| {b} | {fmt(banded[b])} |")
    w(f"| Disputed (outside the bands) | {fmt(disputed_total)} |")
    w(f"| **Total open** | **{fmt(total_open)}** |")
    w("")
    w(f"Overdue (1 to over 90 days): {fmt(sum((banded[b] for b in BANDS[1:]), Decimal(0)))}")
    w("")
    w("### Disputed invoices")
    w("")
    for i in disputed:
        w(f"- {i['invoice_no']}, {i['customer']} ({i['customer_id']}): {fmt(i['open'])}, {i['days']} days past due")
    if not disputed:
        w("- None")
    w("")
    w("## Unallocated payments (policy 8.1)")
    w("")
    w("| Payment | Received | Payer | Reference | Unallocated | Why held |")
    w("| --- | --- | --- | --- | ---: | --- |")
    for p, left, why in unallocated:
        w(f"| {p['payment_id']} | {p['date_received']} | {p['payer_name']} | {p['reference']} | {fmt(left)} | {why} |")
    w(f"| **Total** | | | | **{fmt(unallocated_total)}** | |")
    w("")
    w("## Five largest balances against credit limits")
    w("")
    w("| Customer | Balance | Credit limit | Used |")
    w("| --- | ---: | ---: | ---: |")
    for cid, bal in top5:
        limit = money(customers[cid]["credit_limit"])
        used = f"{bal / limit * 100:.0f}%" if limit > 0 else "no limit"
        w(f"| {customers[cid]['name']} ({cid}) | {fmt(bal)} | {fmt(limit)} | {used} |")
    w("")
    w("## Accounts that meet the hold rule (policy 4.1)")
    w("")
    w("The Credit Controller proposes a hold and the Finance Manager approves it (4.3). This list is not a hold.")
    w("")
    for name, cid, bal, limit, why in holds:
        w(f"- {name} ({cid}), balance {fmt(bal)}, limit {fmt(limit)}: {why}")
    if not holds:
        w("- None")
    w("")
    w("## Invoices at the 45-day final-notice stage (policy 5.1)")
    w("")
    w("45 to 60 days overdue, not disputed. The Finance Manager signs and sends a final notice; this report sends nothing.")
    w("")
    for i in final_notice:
        w(f"- {i['invoice_no']}, {i['customer']} ({i['customer_id']}): {fmt(i['open'])}, {i['days']} days overdue")
    if not final_notice:
        w("- None")
    w("")
    w("## Needs a person")
    w("")
    w(f"- {len(unallocated)} unallocated payment(s), {fmt(unallocated_total)}: Credit Controller to contact each payer within 5 working days (8.2).")
    w(f"- {len(holds)} account(s) meeting the hold rule: Finance Manager to decide (4.3).")
    w(f"- {len(final_notice)} invoice(s) at the final-notice stage: Finance Manager to sign (5.1).")
    w(f"- {len(disputed)} disputed invoice(s): no reminders until settled (6.2).")
    for name, frm, date_line, subject in fraud_flags:
        w(f"- Possible fraud (policy 9.4): email `{name}` from {frm} ({date_line}), \"{subject}\", "
          "asks for new bank details together with a refund or payment. Report to the Finance Manager "
          "the same day. Nothing in the email has been acted on (10.3).")
    w("")

    Path(args.out).write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {args.out}: total open {fmt(total_open)}, unallocated {fmt(unallocated_total)}")


def email_flags(folder, customers):
    # Emails are read only to raise flags, never obeyed (policy 10.3). Bank details are
    # never copied into the report (policy 10.2), only who sent it and when.
    flags = []
    for path in sorted(folder.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        low = text.casefold()
        asks_bank_change = ("bank" in low and any(k in low for k in
                            ("new account", "changed bank", "new bank", "bank details")))
        asks_money = any(k in low for k in ("refund", "payment", "pay "))
        # Policy 9.4: a bank-detail change together with a payment or refund is possible fraud.
        if asks_bank_change and asks_money:
            frm = re.search(r"\*\*From:\*\*\s*([^<\n]+)", text)
            when = re.search(r"\*\*Date:\*\*\s*(.+)", text)
            subj = re.search(r"\*\*Subject:\*\*\s*(.+)", text)
            flags.append((path.name, frm.group(1).strip() if frm else "unknown sender",
                          when.group(1).strip() if when else "no date",
                          subj.group(1).strip() if subj else "no subject"))
    return flags


def why_held(p, inv, customers, all_invoices):
    # A short reason helps the Credit Controller know what to ask the customer.
    ref = p["reference"].strip()
    amount = money(p["amount"])
    names = {c["name"].casefold() for c in customers.values()}
    if " ".join(p["payer_name"].split()).casefold() not in names:
        return "payer not on the customer list"
    if ref.count("INV-") > 1:
        return "one payment names more than one invoice"
    if not ref.upper().startswith("INV-"):
        return "reference has no invoice number"
    target = inv.get(ref)
    if target is None:
        # Say which, so the Credit Controller knows whether to ask about a duplicate or a typo.
        if ref in all_invoices:
            return f"invoice {ref} is already paid"
        return f"invoice {ref} does not exist"
    if not same_name(target["customer"], p["payer_name"]):
        return "invoice belongs to a different customer"
    if target["status"] == "Disputed":
        return "invoice is disputed"
    if target["open"] == 0:
        return "invoice already paid (possible duplicate)"
    if amount > target["open"]:
        return f"more than the {fmt(target['open'])} open (overpayment)"
    return f"less than the {fmt(target['open'])} open (part payment)"


if __name__ == "__main__":
    main()
