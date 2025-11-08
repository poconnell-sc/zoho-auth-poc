import csv
import io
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

full_sheet = sheet.get_worksheet_csv(
    spreadsheet_id=os.getenv("ZOHO_SHEET_API_SPREADSHEET_ID"),
    worksheet_name="VPN"
)

net_sheet = "net_sheet.csv"

net_array = []
full_array = []

with open(net_sheet, newline='') as csv_file:
    linereader = csv.reader(csv_file)
    print('Generating sheet one array for comparison..')
    for row in linereader:       
        net_array.append(row)
    print('Array one generation completed')

# Convert bytes to string, then to file-like object
csv_file = io.StringIO(full_sheet.decode('utf-8'))
linereader = csv.reader(csv_file)
print('Generating sheet two array for comparison..')
for row in linereader:
    if len(row[0]) == 6:
        full_array.append(row)  # Don't forget to append!
print('Array two generation completed')

for row in full_array[:]:
    for i in net_array:
        if row[0] == i[0]:
            print(f'{row[0]} found in net_array, removing from full_array')
            full_array.remove(row)
        if len(row[0]) != 6:
            full_array.remove(row)
            print(f'Removed {row}')

for row in full_array[:]:
    if row[0][:2] != 'RD':
        full_array.remove(row)
        print(f'Empty row: >> {row[0]} << removed')

with open("net_sheet_updated.csv", "a", newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerows(net_array)

with open("net_sheet_updated.csv", "a", newline='') as csv_file:
    writer = csv.writer(csv_file)
    for row in full_array:
        switch_host = int(row[3].split(".")[-1]) + 1
        nuc_host = int(row[3].split(".")[-1]) + 2
        speaker_host = int(row[3].split(".")[-1]) + 3
        fisheye_host = int(row[3].split(".")[-1]) + 4
        camera1_host = int(row[3].split(".")[-1]) + 5
        camera2_host = int(row[3].split(".")[-1]) + 6
        relay_host = int(row[3].split(".")[-1]) + 7
        pve_host = int(row[2].split(".")[2]) - 1
        scripted_host = int(row[2].split(".")[2])
        
        
        switch_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(switch_host)
        nuc_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(nuc_host)
        speaker_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(speaker_host)
        fisheye_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(nuc_host)
        camera1_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(camera1_host)
        camera2_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(camera2_host)
        relay_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(relay_host)
        pve_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(pve_host)
        scripted_ip = f'{row[3].split(".")[0]}' + '.' + f'{row[3].split(".")[1]}' + '.' + f'{row[3].split(".")[2]}' + '.' + str(scripted_host)

        writer.writerow([row[0], row[3], f'{switch_ip}', f'{nuc_ip}', f'{speaker_ip}', f'{fisheye_ip}', f'{camera1_ip}', f'{camera2_ip}','','', f'{relay_ip}', f'{pve_ip}', f'{scripted_ip}'])

counter = 1
with open(r"net_sheet_updated.csv", "r", newline='') as csv_file:
    reader = csv.reader(csv_file)
    for row in reader:
        print(row)
        counter += 1
print(f'{counter} total units listed')
