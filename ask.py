import os
import json
import csv
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

instructions = (
    "Extract these fields from the invoice and reply with only JSON, "
    "no extra words, using the keys invoice_no, date, customer, total, "
    "and needs_review. Set needs_review to true if any field is missing, "
    "unclear or you are not sure, otherwise false."
)

rows = []

for name in sorted(os.listdir("invoices")):
    path = os.path.join("invoices", name)

    if name.endswith(".txt"):
        with open(path, encoding="utf-8") as f:
            contents = [instructions + "\n" + f.read()]
    elif name.endswith(".pdf"):
        with open(path, "rb") as f:
            pdf = types.Part.from_bytes(data=f.read(), mime_type="application/pdf")
        contents = [pdf, instructions]
    else:
        continue

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents,
    )

    text = response.text.strip().replace("```json", "").replace("```", "")
    row = json.loads(text)
    row["file"] = name
    rows.append(row)
    print("Done:", name)

with open("invoices.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Saved", len(rows), "invoices")