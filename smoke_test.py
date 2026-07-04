import requests
from pathlib import Path

base = "http://127.0.0.1:8000"
pdf = Path("assets/DIABETES.pdf")

with pdf.open("rb") as f:
    upload = requests.post(
        base + "/upload_pdfs/",
        files=[("files", (pdf.name, f, "application/pdf"))],
        timeout=120,
    )

print("UPLOAD_STATUS", upload.status_code)
print("UPLOAD_BODY", upload.text[:1000])

ask = requests.post(
    base + "/ask/",
    data={"question": "What is diabetes?"},
    timeout=120,
)

print("ASK_STATUS", ask.status_code)
print("ASK_BODY", ask.text[:1000])
