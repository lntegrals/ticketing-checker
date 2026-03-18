import pandas as pd

REQUIRED_FIELDS = ["email", "first_name", "last_name"]


def check_csv(file_path):
    df = pd.read_csv(file_path)
    report = {}

    missing_fields = [field for field in REQUIRED_FIELDS if field not in df.columns]
    report["missing_fields"] = missing_fields

    null_counts = df.isnull().sum().to_dict()
    report["null_counts"] = null_counts

    duplicates = df.duplicated().sum()
    report["duplicates"] = int(duplicates)

    if "email" in df.columns:
        invalid_emails = df[~df["email"].astype(str).str.match(r"[^@]+@[^@]+\.[^@]+")]
        report["invalid_emails"] = len(invalid_emails)
    else:
        report["invalid_emails"] = "N/A"

    score = 100
    score -= len(missing_fields) * 20
    score -= duplicates * 2

    if isinstance(report["invalid_emails"], int):
        score -= report["invalid_emails"] * 2

    report["score"] = int(max(score, 0))

    return report

if __name__ == "__main__":
    result = check_csv("sample_messy.csv")

    print("\n=== READINESS REPORT ===")
    for key, value in result.items():
        print(f"{key}: {value}")