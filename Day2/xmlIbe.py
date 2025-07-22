import requests
import os
from bs4 import BeautifulSoup

from getWebData import response

url = "http://161.92.167.173"
file_path = os.curdir + '\\request.xml'

with open(file_path, 'rb') as f:
    response.post(url, files = f)
# response = requests.post(url, data = {"modality": "ECG", "options": "ADT_ORDERS", "maxlistsize": "200", "username": "IECGUser", "password": "Nextgen!"})
# response = requests.get(url, files = '''<?xml version="1.0" encoding="UTF-16"?>
# <worklistrequest xmlns="http://www3.medical.philips.com" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.01">
# 	<requestinfo>
# 		<modality>ECG</modality>
# 		<options>ADT_ORDERS</options>
# 		<maxlistsize>20</maxlistsize>
# 		<entities>AA1_ER,AA1_Floor1,AA1_Floor2,AA2_4East,AA2_4South,AA2_ER,AA3_Card,AA3_ER,AA3_Inpatient,UNASSIGNED</entities>
# 		<searchparams>
# 			<ordernumber></ordernumber>
# 			<startdatetime></startdatetime>
# 			<enddatetime></enddatetime>
# 			<patientID></patientID>
# 			<accountnumber></accountnumber>
# 			<alternatepatientID></alternatepatientID>
# 			<encounterID></encounterID>
# 			<patientlastname></patientlastname>
# 			<patientfirstname></patientfirstname>
# 			<patientmiddlename></patientmiddlename>
# 			<patientdateofbirth></patientdateofbirth>
# 			<gender></gender>
# 			<roomnumber></roomnumber>
# 			<bednumber></bednumber>
# 			<unitnumber></unitnumber>
# 			<priority></priority>
# 		</searchparams>
# 	</requestinfo>
# 	<accessinfo>
# 		<username>IECGUser</username>
# 		<password>Nextgen!</password>
# 		<domain></domain>
# 		<deviceID></deviceID>
# 	</accessinfo>
# </worklistrequest>
# ''')

print(response.status_code)
if response.status_code == 200:
    print("response.text: ", response.text)
    soup = BeautifulSoup(response.text, "xml.parser")
    # links = soup.find_all("a")
    # for link in links:
    #     print(link.get("href"))
    #     print(link.get("name"))
    #     print(link.get("class"))
else:
    print("Request failed.")