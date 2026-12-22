import os
import json
import pandas as pd
import streamlit as st
from google import genai
from google.genai import types

st.title("Invoice Reader")

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

instructions = (
    "Extract these fields from the invoice and reply with only JSON, "
    "no extra words, using the keys invoice_no, date, customer, total, "
    "and needs_review. Set needs_review to true if any field is missing, "
    "unclear or you are not sure, otherwise false."
)

files = st.file_uploader(
    "Drop invoices here", type=["txt", "pdf"], accept_multiple_files=True
)

if files and st.button("Read invoices"):
    rows = []
    for f in files:
        if f.name.endswith(".pdf"):
            pdf = types.Part.from_bytes(data=f.read(), mime_type="application/pdf")
            contents = [pdf, instructions]
        else:
            contents = [instructions + "\n" + f.read().decode("utf-8")]

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
        )
        text = response.text.strip().replace("```json", "").replace("```", "")
        row = json.loads(text)
        row["file"] = f.name
        rows.append(row)

    df = pd.DataFrame(rows)
    st.dataframe(df)
    st.download_button("Download CSV", df.to_csv(index=False), "invoices.csv")