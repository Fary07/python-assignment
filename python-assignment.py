"""Simple analysis of invoiced OA article charges at Biology Centre CAS."""
import csv
import statistics
import matplotlib.pyplot as plt

from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "oa_apc_data.csv"
YEARS = [2023, 2024, 2025]


def read_costs(filename):
    """Return a dictionary of positive CZK costs grouped by year."""
    costs = {year: [] for year in YEARS}
    with open(filename, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            year = int(row["year"])
            amount = float(row["cost_czk"])
            if year in costs and amount > 0:
                costs[year].append(amount)
    return costs


def compare_years(costs):
    """Calculate the mean and median cost for each year."""
    means = []
    medians = []
    for year in YEARS:
        values = costs[year]
        if values:
            means.append(statistics.mean(values))
            medians.append(statistics.median(values))
        else:
            means.append(0)
            medians.append(0)
        print(f"{year}: {len(values)} articles, "
              f"mean {means[-1]:,.0f} CZK, median {medians[-1]:,.0f} CZK")
    return means, medians


def make_chart(means, medians):
    """Save a comparison chart as a PNG file."""
    positions = list(range(len(YEARS)))
    left = [x - 0.2 for x in positions]
    right = [x + 0.2 for x in positions]
    plt.bar(left, means, width=0.4, label="Mean APC")
    plt.bar(right, medians, width=0.4, label="Median APC")
    plt.xticks(positions, YEARS)
    plt.ylabel("Cost per invoiced article (CZK)")
    plt.title("Biology Centre: invoiced OA charges, 2023-2025")
    plt.legend()
    plt.tight_layout()
    plt.savefig(Path(__file__).resolve().parent / "oa_mean_median.png", dpi=160)
    plt.close()


if __name__ == "__main__":
    data = read_costs(DATA_FILE)
    mean_costs, median_costs = compare_years(data)
    make_chart(mean_costs, median_costs)
