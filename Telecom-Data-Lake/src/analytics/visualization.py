import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "reports" / "region_usage.csv"
OUTPUT_FILE = BASE_DIR / "reports" / "telecom_dashboard.html"

regions = []

with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        regions.append({
            "region": row["region"],
            "usage": float(row["total_data_usage"])
        })

maximum = max((item["usage"] for item in regions), default=1)

bars = ""

for item in regions:
    percentage = item["usage"] / maximum * 100

    bars += f"""
    <div class="item">
        <div class="details">
            <span>{item['region']}</span>
            <strong>{item['usage']:,.2f} GB</strong>
        </div>
        <div class="track">
            <div class="bar" style="width:{percentage:.2f}%"></div>
        </div>
    </div>
    """

total_usage = sum(item["usage"] for item in regions)

html = f"""
<!DOCTYPE html>
<html>
<head>
<title>Telecom Analytics Dashboard</title>
<style>
body {{
    font-family: Arial, sans-serif;
    background: #101827;
    color: white;
    padding: 35px;
}}
.container {{
    max-width: 850px;
    margin: auto;
    background: #1e293b;
    padding: 30px;
    border-radius: 15px;
}}
h1 {{ color: #38bdf8; }}
.card {{
    background: #334155;
    padding: 20px;
    border-radius: 10px;
    margin: 20px 0;
}}
.item {{ margin: 25px 0; }}
.details {{
    display: flex;
    justify-content: space-between;
    margin-bottom: 10px;
}}
.track {{
    background: #475569;
    height: 14px;
    border-radius: 10px;
}}
.bar {{
    background: #38bdf8;
    height: 14px;
    border-radius: 10px;
}}
</style>
</head>
<body>
<div class="container">
    <h1>Telecom Data Lake Dashboard</h1>
    <p>Regional Internet Usage Analysis</p>

    <div class="card">
        <h2>{total_usage:,.2f} GB</h2>
        <p>Total Data Usage</p>
        <h3>{len(regions)} Regions</h3>
    </div>

    <h2>Region-wise Usage</h2>
    {bars}
</div>
</body>
</html>
"""

OUTPUT_FILE.write_text(html, encoding="utf-8")

print("Dashboard generated successfully!")
print("Dashboard location:", OUTPUT_FILE)
