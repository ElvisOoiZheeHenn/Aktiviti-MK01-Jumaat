from datetime import datetime

def sahkan_input(nama, nokp):

    if nama.strip() == "":
        return False, "Nama tidak boleh kosong."

    if len(nokp) != 12 or not nokp.isdigit():
        return False, "Nombor kad pengenalan mestilah 12 digit angka."

    try:
        datetime.strptime(nokp[:6], "%y%m%d")
    except ValueError:
        return False, "6 digit pertama No. KP mestilah tarikh yang sah (YYMMDD)."

    return True, ""

def dapatkan_nama_berformat(nama, nokp):
    last_digit = int(nokp[-1])

    if last_digit % 2 == 1:
        gelaran = "Encik"
    else:
        gelaran = "Cik"

    return f"{gelaran} {nama}"


def kira_umur(nokp):
    today = datetime.now()

    yy = int(nokp[:2])
    mm = int(nokp[2:4])

    current_yy = today.year % 100

    if yy <= current_yy:
        birth_year = 2000 + yy
    else:
        birth_year = 1900 + yy

    total_months = (today.year * 12 + today.month) - (birth_year * 12 + mm)

    years = total_months // 12
    months = total_months % 12

    return f"Anda berumur {years} tahun {months} bulan"