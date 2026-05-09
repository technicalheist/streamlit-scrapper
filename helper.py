from urllib.parse import urlparse, parse_qs
import requests
import json
from datetime import datetime, timedelta
import json
import csv

def get_start_and_end_dates():
    start_date = datetime.now().strftime('%Y-%m-%d')
    end_date = (datetime.now() + timedelta(days=365)).strftime('%Y-%m-%d')
    return start_date, end_date

def get_url_parameters(url):
    parsed_url = urlparse(url)
    return parse_qs(parsed_url.query)

def get_token():
    url = "https://identityapi.mgmresorts.com/identity/authorization/v1/anon/user/token"
    response = requests.get(url)
    jsn = response.text
    obj = json.loads(jsn)
    token = obj["access_token"]
    return token

def post_request(property_id, numAdults=2):
    start_date, end_date = get_start_and_end_dates()
    token = get_token()
    url = "https://api.mgmresorts.com/graphql-next"
    payload = json.dumps({
    "operationName": "GetCalendarPrices",
    "variables": {
        "endDate":end_date,
        "numAdults": numAdults,
        "propertyId": property_id,
        "startDate": start_date
    },
    "query": "query GetCalendarPrices($propertyId: String!, $startDate: String!, $endDate: String!, $numAdults: Int!, $myVegasRedemptionCode: String, $promo: String, $roomTypeIds: String, $programId: String, $totalNights: Int) {\n  calendarPrices(\n    queryParams: {propertyId: $propertyId, startDate: $startDate, endDate: $endDate, numAdults: $numAdults, myVegasRedemptionCode: $myVegasRedemptionCode, promo: $promo, roomTypeIds: $roomTypeIds, programId: $programId, totalNights: $totalNights}\n  ) {\n    status\n    date\n    roomTypeId\n    programId\n    isComp\n    isPOApplicable\n    totalCompNights\n    price\n    totalNightlyTripPrice\n    totalNightlyTripBasePrice\n    averageNightlyTripPrice\n    averageNightlyTripBasePrice\n    pricingMode\n    __typename\n  }\n}\n"
    })
    headers = {
    'Authorization': "Bearer "+token,
    'Content-Type': 'application/json',
    'apollographql-client-name': 'dbx-room-booking',
    'x-mgm-channel': 'web',
    'x-mgm-correlation-id': 'your-correlation-id-here',
    'x-mgm-source': 'your-source-id-here',
    'Cookie': '_abck=YOUR_ABCK_COOKIE_HERE; ak_bmsc=YOUR_AK_BMSC_COOKIE_HERE; bm_sv=YOUR_BM_SV_COOKIE_HERE; bm_sz=YOUR_BM_SZ_COOKIE_HERE'
    }

    response = requests.request("POST", url, headers=headers, data=payload)

    return response.text


def make_csv_file(property_id, numAdults=2):
    json_data = post_request(property_id, numAdults)
    data = json.loads(json_data)
    csv_file_path = "files/"+property_id+".csv"; 
    if "data" in data:
        calendar_prices = data['data']['calendarPrices']
        with open(csv_file_path, 'w', newline='') as csvfile:
            if calendar_prices:
                fieldnames = calendar_prices[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                for row in calendar_prices:
                    writer.writerow(row)
                status = "success"
                return csv_file_path, status
    else:
        return data, "error"
