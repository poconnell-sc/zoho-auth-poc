from zoho_auth import ZohoAuth
from zoho_sheet_client import ZohoSheetClient
from dotenv import load_dotenv
import os

load_dotenv()

auth = ZohoAuth(
    client_id=os.getenv("ZOHO_CLIENT_ID"),
    client_secret=os.getenv("ZOHO_CLIENT_SECRET"),
    refresh_token=os.getenv("ZOHO_REFRESH_TOKEN"),
    redirect_uri=os.getenv("ZOHO_REDIRECT_URI")
)

sheet = ZohoSheetClient(auth)

csv_content = sheet.get_worksheet_csv(
    spreadsheet_id=os.getenv("ZOHO_SHEET_API_SPREADSHEET_ID"),
    worksheet_name="VPN"
)
with open("Sentra_net_sheet_full.csv", "wb") as file:
    file.write(csv_content)
print("CSV file 'Sentra_net_sheet_full.csv' created successfully.")


