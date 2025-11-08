import csv
import io
import os
import sys
import psutil
from zoho_auth import ZohoAuth
from zoho_sheet_client import ZohoSheetClient
from dotenv import load_dotenv
from pathlib import Path
from shutil import copy
import requests
from more_itertools import unique_everseen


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
main = "net_sheet.csv"
backup = "net_sheet_backup.csv"

net_sheet = main

net_array = []
full_array = []

def restart_program():
    """Restarts the current program, with file objects and descriptors
       cleanup
    """

    try:
        p = psutil.Process(os.getpid())
        for handler in p.open_files() + p.net_connections():
            if hasattr(handler, 'path') and handler.path.startswith('C:\\Windows\\System32'): # type: ignore
                break
            elif hasattr(handler, 'fd'):
                os.close(handler.fd)
            
    except Exception as e:
        print(e)

        python = sys.executable
        os.execl(python, python, *sys.argv)

def download_file(url):
    response = requests.get(url)
    if "content-disposition" in response.headers:
        content_disposition = response.headers["content-disposition"]
        filename = content_disposition.split("filename=")[1]
    else:
        filename = url.split("/")[-1]

    with open(filename, mode="wb") as file:
        file.write(response.content)
    print(f"Downloaded file {filename}")

    verify_files(main, backup)

def verify_files( main, backup):

    if not os.path.isfile(main):
        print("Main net sheet file does not exist.")
        
        if not os.path.isfile(backup):
            
            print("Backup file does not exist.")
            csv_content = sheet.get_worksheet_csv(
                spreadsheet_id="nu0vc50cfeaa1eb98428eb32f6d628389eeb3",
                worksheet_name="old"
            )

            with open(main, "wb") as file:
                file.write(csv_content)
            print("CSV file 'net_sheet.csv' restored from cloud.")
            
            restart_program()
            copy(main, backup)
            return  # Exit function after restart (safety)
            
        copy(backup, main)
        print("Backup file restored.")
        restart_program()

    else:
        copy(main, backup)

# Verify files exist before processing
verify_files(main, backup)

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
            #print(f'{row[0]} found in net_array, removing from full_array')
            full_array.remove(row)
            break  # Stop checking once removed
        if len(row[0]) != 6:
            full_array.remove(row)
            #print(f'Removed {row}')
            break  # Stop checking once removed

for row in full_array[:]:
    if row[0][:2] != 'RD':
        full_array.remove(row)
        #print(f'Empty row: >> {row[0]} << removed')


try:
    os.replace(main, backup)  # Changed 'source, dest' to 'main, backup'
    print("Source path renamed to destination path successfully.")

# If Source is a file 
# but destination is a directory
except IsADirectoryError:
    print("Source is a file but destination is a directory.")

# If source is a directory
# but destination is a file
except NotADirectoryError:
    print("Source is a directory but destination is a file.")

# For permission related errors
except PermissionError:
    print("Operation not permitted.")

# For other errors
except OSError as error:
    print(error)   


with open("temp_net_sheet.csv", "a", newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerows(net_array)

with open("temp_net_sheet.csv", "a", newline='') as csv_file:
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
os.replace('temp_net_sheet.csv', main)

with open(main, 'r') as f, open('temp_net_sheet.csv', 'w') as out_file:
    out_file.writelines(unique_everseen(f))

os.replace('temp_net_sheet.csv', main)

# Verify file integrity after all operations
verify_files(main, backup)
 
counter = 1
with open(main, "r", newline='') as csv_file:
    reader = csv.reader(csv_file)
    for row in reader:
        #print(row)
        counter += 1
print(f'{counter} total units listed')
