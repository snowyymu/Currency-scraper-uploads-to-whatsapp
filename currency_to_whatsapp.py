import pywhatkit
from bs4 import BeautifulSoup
import requests


base = "MUR"
targets = {
    "MYR": "Malaysian Ringgit",
    "CAD": "Canadian Dollar",
    "AUD": "Australian Dollar"
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def get_rates():
    results = []
    for code, name in targets.items():
        url = f"https://www.google.com/finance/quote/{code}-{base}"
        try:
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')
            rate_element = soup.find("div", class_="YMlKec fxKbKc")
            rate = rate_element.text if rate_element else "N/A"
            results.append(f"1 {name} ({code}) --> {rate} Mauritian Rupees (MUR)")
        except:
            results.append(f"Error fetching {code}")
    return "\n".join(results)


output_to_whatsapp = (f"""
========================================
 GLOBAL CURRENCY UPDATE (Base: 1 {base})
----------------------------------------
{get_rates()}
========================================
""")

print(output_to_whatsapp)


pywhatkit.sendwhatmsg_to_group_instantly("insert_group_link", f"{output_to_whatsapp}",tab_close= True, close_time=30)

print("Successful") 
