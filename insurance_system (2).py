"""Insurance Management System: loads and saves CSV files, then analyses them.

Files (kept in the folder you run this from):
  customers.csv : Customer ID,Name,Age,Gender,Income
  policies.csv  : Policy ID,Customer ID,Policy Type,Coverage,Status
  claims.csv    : Claim ID,Policy ID,Claim Amount,Status
"""
import math
import os

import pandas as pd

TABLES = {
    "customers": ["Customer ID", "Name", "Age", "Gender", "Income"],
    "policies": ["Policy ID", "Customer ID", "Policy Type", "Coverage", "Status"],
    "claims": ["Claim ID", "Policy ID", "Claim Amount", "Status"],
}
AUTO_APPROVE_LIMIT = 500000  # demo rule, not a real approval policy
MAX_AGE = 120
BMI_RANGE = (10, 80)
GENDERS = ["Male", "Female", "Other"]
# column: (minimum, must be a whole number)
NUMBERS = {
    "Customer ID": (1, True), "Policy ID": (1, True), "Claim ID": (1, True),
    "Age": (1, True), "Income": (0, False),
    "Coverage": (1, False), "Claim Amount": (1, False),
}
CHOICES = {
    ("customers", "Gender"): GENDERS,
    ("policies", "Policy Type"): ["Health", "Life", "Auto"],
    ("policies", "Status"): ["Active", "Inactive"],
    ("claims", "Status"): ["Approved", "Under Review", "Rejected"],
}


def ask_number(prompt, kind=float, minimum=0, maximum=None):
    while True:
        try:
            value = kind(input(prompt))
            if math.isfinite(value) and value >= minimum and (maximum is None or value <= maximum):
                return value
        except ValueError:
            pass
        limit = f" and at most {maximum}" if maximum is not None else ""
        print(f"Enter a number, at least {minimum}{limit}.")


def ask_choice(prompt, choices):
    while True:
        value = input(prompt).strip().title()
        if value in choices:
            return value
        print("Choose one of:", ", ".join(choices))


class InsuranceSystem:
    def __init__(self):
        self.data = {name: self.load(name) for name in TABLES}
        self.check_links()

    def load(self, name):
        path, columns = f"{name}.csv", TABLES[name]
        if not os.path.exists(path):
            return pd.DataFrame(columns=columns)
        try:
            df = pd.read_csv(path, encoding="utf-8-sig")
        except (OSError, ValueError) as error:
            raise SystemExit(f"Cannot read {path}: {error}")
        df.columns = df.columns.str.strip()
        missing = set(columns) - set(df.columns)
        if missing:
            raise SystemExit(f"{path} is missing columns: {', '.join(sorted(missing))}")
        self.validate(name, df)
        return df  # extra columns are kept

    def validate(self, name, df):
        path, key = f"{name}.csv", TABLES[name][0]

        def check(bad, message):
            if bad.any():
                rows = ", ".join(str(i + 2) for i in df.index[bad])
                raise SystemExit(f"{path}: {message} (rows {rows})")

        for column in TABLES[name]:
            check(df[column].isna(), f"blank {column}")
            if column in NUMBERS:
                values = pd.to_numeric(df[column], errors="coerce")
                minimum, whole = NUMBERS[column]
                bad = ~(values >= minimum) | (values == math.inf)
                if whole:
                    bad |= values % 1 != 0
                if column == "Age":
                    bad |= values > MAX_AGE
                check(bad, f"invalid {column}")
                df[column] = values.astype("int64" if whole else "float64")
            else:
                df[column] = df[column].astype(str).str.strip()
                check(df[column] == "", f"blank {column}")
                if (name, column) in CHOICES:
                    df[column] = df[column].str.title()
                    check(~df[column].isin(CHOICES[name, column]), f"invalid {column}")
        check(df[key].duplicated(), f"duplicate {key}")

    def check_links(self):
        customers, policies, claims = (self.data[n] for n in TABLES)
        if not policies["Customer ID"].isin(customers["Customer ID"]).all():
            raise SystemExit("policies.csv refers to a customer that does not exist")
        if not claims["Policy ID"].isin(policies["Policy ID"]).all():
            raise SystemExit("claims.csv refers to a policy that does not exist")

    def save(self, name):
        try:
            self.data[name].to_csv(f"{name}.csv", index=False)
            return True
        except OSError as error:
            print(f"Could not save {name}.csv: {error}")
            return False

    def add(self, name, row):
        new = pd.DataFrame([row])
        old = self.data[name]
        self.data[name] = new if old.empty else pd.concat([old, new], ignore_index=True)
        if self.save(name):
            print("Saved successfully!")
        else:
            self.data[name] = old

    def find(self, name, key):
        df = self.data[name]
        match = df[df[TABLES[name][0]] == key]
        return None if match.empty else match.iloc[0]

    def new_id(self, name):
        key = ask_number(f"{TABLES[name][0]}: ", int, 1)
        if self.find(name, key) is not None:
            print("That ID already exists!")
            return None
        return key

    def register_customer(self):
        cid = self.new_id("customers")
        if cid is None:
            return
        name = input("Name: ").strip()
        if not name:
            print("Name cannot be empty!")
            return
        self.add("customers", {
            "Customer ID": cid, "Name": name,
            "Age": ask_number("Age: ", int, 1, MAX_AGE),
            "Gender": ask_choice("Gender (Male/Female/Other): ", GENDERS),
            "Income": ask_number("Annual Income: "),
        })

    def calculate_premium(self):
        customer = self.find("customers", ask_number("Customer ID: ", int, 1))
        if customer is None:
            print("Customer not found!")
            return
        bmi = ask_number("BMI: ", float, *BMI_RANGE)
        smoker = ask_choice("Smoker (Yes/No): ", ["Yes", "No"])
        # Illustrative formula. Age loadings stack: over 60 adds 3000 + 5000.
        premium = 5000
        premium += 3000 if customer["Age"] > 40 else 0
        premium += 5000 if customer["Age"] > 60 else 0
        premium += 2500 if bmi >= 30 else 0
        premium += 10000 if smoker == "Yes" else 0
        print(f"Estimated Annual Premium: ₹{premium:,.2f}")

    def create_policy(self):
        pid = self.new_id("policies")
        if pid is None:
            return
        cid = ask_number("Customer ID: ", int, 1)
        if self.find("customers", cid) is None:
            print("Customer not found!")
            return
        self.add("policies", {
            "Policy ID": pid, "Customer ID": cid,
            "Policy Type": ask_choice("Type (Health/Life/Auto): ", ["Health", "Life", "Auto"]),
            "Coverage": ask_number("Coverage Amount: ", float, 1),
            "Status": "Active",
        })

    def submit_claim(self):
        pid = ask_number("Policy ID: ", int, 1)
        policy = self.find("policies", pid)
        if policy is None or policy["Status"] != "Active":
            print("Policy not found or inactive!")
            return
        claim_id = self.new_id("claims")
        if claim_id is None:
            return
        claims = self.data["claims"]
        counted = (claims["Policy ID"] == pid) & (claims["Status"] != "Rejected")
        used = claims.loc[counted, "Claim Amount"].sum()
        remaining = policy["Coverage"] - used
        amount = ask_number("Claim Amount: ", float, 1)
        if amount > remaining:
            print(f"Exceeds remaining coverage of ₹{remaining:,.2f}")
            return
        status = "Approved" if amount <= AUTO_APPROVE_LIMIT else "Under Review"
        self.add("claims", {"Claim ID": claim_id, "Policy ID": pid,
                            "Claim Amount": amount, "Status": status})
        print("Claim Status:", status)

    def deactivate_policy(self):
        pid = ask_number("Policy ID: ", int, 1)
        policy = self.find("policies", pid)
        if policy is None or policy["Status"] != "Active":
            print("Policy not found or already inactive!")
            return
        df = self.data["policies"]
        row = df["Policy ID"] == pid
        df.loc[row, "Status"] = "Inactive"
        if self.save("policies"):
            print("Policy deactivated.")
        else:
            df.loc[row, "Status"] = "Active"

    def review_claim(self):
        claims = self.data["claims"]
        pending = claims[claims["Status"] == "Under Review"]
        if pending.empty:
            print("No claims are waiting for review.")
            return
        print(pending.to_string(index=False))
        claim_id = ask_number("Claim ID to review: ", int, 1)
        row = claims["Claim ID"] == claim_id
        if claim_id not in pending["Claim ID"].values:
            print("That claim is not under review.")
            return
        decision = ask_choice("Decision (Approve/Reject/Cancel): ",
                              ["Approve", "Reject", "Cancel"])
        if decision == "Cancel":
            return
        claims.loc[row, "Status"] = "Approved" if decision == "Approve" else "Rejected"
        if self.save("claims"):
            print("Claim updated.")
        else:
            claims.loc[row, "Status"] = "Under Review"

    def show_records(self):
        for name, df in self.data.items():
            print(f"\n--- {name.upper()} ---")
            print(df.to_string(index=False) if not df.empty else "No records.")

    def analytics(self):
        customers, policies, claims = (self.data[n] for n in TABLES)
        print("\nCustomers:", len(customers))
        print("Policies:", len(policies))
        print("Claims:", len(claims))
        print(f"Total Coverage: ₹{policies['Coverage'].sum():,.2f}")
        amounts = claims.groupby("Status")["Claim Amount"].sum()
        print(f"Total Requested: ₹{claims['Claim Amount'].sum():,.2f}")
        for label, status in [("Approved", "Approved"), ("Rejected", "Rejected"),
                              ("Pending", "Under Review")]:
            print(f"Total {label}: ₹{amounts.get(status, 0):,.2f}")
        if not customers.empty:
            print(f"Average Customer Age: {customers['Age'].mean():.1f}")
        if not claims.empty:
            print("\nClaims by status:")
            print(claims.groupby("Status")["Claim Amount"].agg(["count", "sum"]).to_string())
            decided = claims[claims["Status"] != "Under Review"]
            if not decided.empty:
                rate = (decided["Status"] == "Approved").mean()
                print(f"Approval Rate (decided claims): {rate:.1%}")
        if not policies.empty:
            print("\nPolicies by type:")
            print(policies.groupby("Policy Type")["Coverage"].agg(["count", "sum"]).to_string())
            merged = claims.merge(policies[["Policy ID", "Policy Type"]], on="Policy ID")
            approved = merged[merged["Status"] == "Approved"]
            if not approved.empty:
                print("\nApproved amount by policy type:")
                print(approved.groupby("Policy Type")["Claim Amount"].sum().to_string())

    def run(self):
        actions = {
            "1": ("Register Customer", self.register_customer),
            "2": ("Calculate Premium", self.calculate_premium),
            "3": ("Create Policy", self.create_policy),
            "4": ("Submit Claim", self.submit_claim),
            "5": ("Show Records", self.show_records),
            "6": ("Analytics", self.analytics),
            "7": ("Deactivate Policy", self.deactivate_policy),
            "8": ("Review Claim", self.review_claim),
        }
        while True:
            print("\n=== INSURANCE MANAGEMENT SYSTEM ===")
            for key, (label, _) in actions.items():
                print(f"{key}. {label}")
            print("9. Exit")
            choice = input("Choice: ").strip()
            if choice == "9":
                break
            if choice in actions:
                actions[choice][1]()
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    InsuranceSystem().run()