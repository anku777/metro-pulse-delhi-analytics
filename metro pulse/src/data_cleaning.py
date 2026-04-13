import json
import pandas as pd
from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir.parent / "source_data" / "delhi_metro_trips.json", "r") as file:
    data = json.load(file)

df = pd.DataFrame(data)

df['From_Station'] = df['From_Station'].str.strip()
df['To_Station'] = df['To_Station'].str.strip()
df['Ticket_Type'] = df['Ticket_Type'].fillna("Unknown")
df['Date'] = pd.to_datetime(df['Date'])

df.to_csv(script_dir.parent / "cleaned_data" / "metro_cleaned.csv", index=False)

print("DONE ✅")