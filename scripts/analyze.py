from pathlib import Path

FILE = Path("../data/metrics.txt")

with open(FILE, "r") as file:
    lines = file.readlines()

report = []

report.append("SYSTEM HEALTH SUMMARY")

for line in lines:

    if "load average" in line:
        report.append("CPU information collected")

    if "/dev/" in line:
        report.append("Disk information collected")

with open("../reports/report.txt", "w") as output:

    for item in report:
        output.write(item + "\n")

print("Report Generated")