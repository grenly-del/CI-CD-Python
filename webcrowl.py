import requests
from bs4 import BeautifulSoup
from datetime import datetime
import pytz

def format_date(date):
    # contoh input dari BMKG (ISO 8601)
    iso_time = "2025-09-22T05:50:29+00:00"

    # parse ke datetime (UTC)
    dt_utc = datetime.fromisoformat(iso_time)

    # konversi ke WIB (Asia/Jakarta)
    wib = pytz.timezone("Asia/Jakarta")
    dt_wib = dt_utc.astimezone(wib)

    # format jadi seperti: Wed Sep 17 18:45:01 WIB 2025
    formatted = dt_wib.strftime("%a %b %d %H:%M:%S") + " WIB " + dt_wib.strftime("%Y")

    return formatted


def scrapweb(url):
    
    # Ambil Data
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "html.parser")
    table = soup.find('table')
    tbody = table.find('tbody')
    rows = tbody.find_all('tr')
    # print(rows)
    data = []

    for i, row in enumerate(rows):
        if i < 1:  # ambil 5 data pertama misalnya
            cols = row.find_all("td")  # ambil semua <td> di dalam <tr>
            dic_col = {}

            if len(cols) >= 6:
                dic_col["tanggal"]   = cols[1].get_text(separator="|", strip=True).split("|")[0]
                dic_col["waktu"]     = cols[1].get_text(separator="|", strip=True).split("|")[1]
                dic_col["magnitudo"] = cols[2].get_text(strip=True)
                dic_col["kedalaman"] = cols[3].get_text(strip=True)
                dic_col["koordinat"] = cols[4].get_text(strip=True)
                dic_col["lokasi"]    = cols[5].get_text(strip=True)

            data.append(dic_col)
        else:
            break

    for i, row in enumerate(data):
        print(f"""
=== BMKG Earthquake Report {format_date(datetime.now())} ===
1. Tanggal : {row["tanggal"]}
2. Waktu : {row["waktu"]}
3. Lokasi : {row["lokasi"]}
4. Berkekuatan : {row["magnitudo"]}
5. Kedalaman : {row["kedalaman"]}
6. Koordinat : {row["koordinat"]}
""")
        

     # tampilkan dan simpan ke file log
    with open("gempabumi.log", "a", encoding="utf-8") as f:
        for row in data:
            report = f"""
=== BMKG Earthquake Report {format_date(datetime.now())} ===
1. Tanggal     : {row["tanggal"]}
2. Waktu       : {row["waktu"]}
3. Lokasi      : {row["lokasi"]}
4. Magnitudo   : {row["magnitudo"]}
5. Kedalaman   : {row["kedalaman"]}
6. Koordinat   : {row["koordinat"]}
"""
            f.write(report + "\n") # simpan ke file
        
    



    # print(new_content)   
    
    # text_konten = [h3.get_text(strip=True) for h3 in daftar_presiden]
    # return text_konten


def main ():
    scrapweb('https://www.bmkg.go.id/gempabumi/gempabumi-realtime')

    # for data in data_res:
    #     print(data)

main()