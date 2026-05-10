"""
Lab 16 - Ohio Unemployment Plot
Author: Hibo Jama
Purpose: Read unemployment data from CSV and plot it using matplotlib
Starter Code: None
Date: 05/2026
"""

import matplotlib.pyplot as plt
import csv
from datetime import datetime

filename = "OHUR.csv"

dates = []
rates = []

try:
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)

        for row in reader:
            try:
                date = datetime.strptime(row[0], "%Y-%m-%d")
                rate = float(row[1])

                dates.append(date)
                rates.append(rate)

            except ValueError:
                print("Skipping invalid row:", row)

except FileNotFoundError:
    print("File not found.")

plt.plot(dates, rates)

plt.title("Ohio Unemployment (by Month): 1976 - 2022")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate")

plt.grid()

plt.savefig("ohio_unemployment.png")

plt.show()