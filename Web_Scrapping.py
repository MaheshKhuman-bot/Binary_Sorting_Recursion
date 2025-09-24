import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook
import time

# Step 1: Setup headers to mimic a browser
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
}

# Step 2: Retry logic for connection
url = "https://www.springsystems.com/partners"
for attempt in range(3):
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            break
    except requests.exceptions.RequestException as e:
        print(f"Attempt {attempt+1} failed: {e}")
        time.sleep(2)
else:
    print("Failed to connect after 3 attempts.")
    exit()

# Step 3: Parse the HTML
soup = BeautifulSoup(response.text, 'html.parser')

# Step 4: Extract partner names
partner_sections = soup.find_all('div', class_='elementor-widget-container')
partners = []

for section in partner_sections:
    text = section.get_text(separator=' ', strip=True)
    if any(keyword in text for keyword in ["Partners", "ShipStation", "NetSuite", "QuickBooks", "Sage", "Ramp Systems"]):
        partners.append(text)

# Step 5: Company info (manually added)
company_info = {
    "Company Name": "Spring Systems",
    "Partners": "; ".join(partners),
    "Email": "info@springsystems.com",  # Placeholder
    "Founder": "Brian Carlgren",
    "Co-Founders": "Not publicly listed"
}

# Step 6: Write to Excel
wb = Workbook()
ws = wb.active
ws.title = "Spring Systems Info"

# Headers
headers_row = list(company_info.keys())
ws.append(headers_row)

# Data row
ws.append([company_info[key] for key in headers_row])

# Save file
wb.save("spring_systems_partners.xlsx")
print("✅ Excel file created: spring_systems_partners.xlsx")