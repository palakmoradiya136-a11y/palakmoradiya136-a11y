"""Rule-based categorization of fictional sample expenses."""
from collections import defaultdict

RULES = {
    "Food": ("cafe", "restaurant", "lunch", "grocery", "coffee"),
    "Transport": ("bus", "train", "fuel", "metro", "cab"),
    "Shopping": ("shirt", "book", "stationery", "shoes"),
    "Bills": ("internet", "electricity", "mobile", "water"),
}

SAMPLE_EXPENSES = [
    ("Cafe lunch", 180),
    ("Metro ticket", 40),
    ("Stationery book", 220),
    ("Mobile bill", 399),
    ("Grocery shopping", 510),
    ("Cab ride", 160),
    ("Coffee", 90),
    ("Misc item", 75),
]

def categorize(description: str) -> str:
    text = description.casefold()
    for category, keywords in RULES.items():
        if any(keyword in text for keyword in keywords):
            return category
    return "Other"

def main() -> None:
    totals = defaultdict(float)
    print("SMART EXPENSE CATEGORIZER")
    print("-" * 28)
    for description, amount in SAMPLE_EXPENSES:
        category = categorize(description)
        totals[category] += amount
        print(f"{description:22} ₹{amount:>6.2f}  -> {category}")

    print("\nTotals by category:")
    for category, total in sorted(totals.items()):
        print(f"{category:12} ₹{total:.2f}")
    print(f"{'Total':12} ₹{sum(totals.values()):.2f}")

if __name__ == "__main__":
    main()
