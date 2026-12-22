Invoice Reader
Reads invoices from PDF and text files using AI and saves the details to a spreadsheet.
What it does
• Takes a batch of invoices (PDF or text).
• Extracts the invoice number, date, customer and total.
• Flags any invoice where something is missing or unclear, so a person can check it.
• Saves everything to a CSV file that opens in Excel.
Why it is useful
Small businesses often type bill details into Excel by hand. This tool does that in seconds and marks the shaky ones for review.
Files
• ask.py reads every file in the invoices folder and writes invoices.csv.
• app.py is a simple web page built with Streamlit. You upload invoices, click a button, and download the results.
How to run it
1.  Install Python.
2.  Install the libraries: pip install google-genai streamlit pandas
3.  Get a free Gemini API key from Google AI Studio.
4.  Set the key in your terminal: set GEMINI_API_KEY=your_key_here
5.  Run the script: python ask.py
6.  Or run the web page: python -m streamlit run app.py
Built with
Python, Streamlit, pandas and the Gemini API.
Note
The sample invoices are fake. Never upload real invoices or API keys to a public repository.
