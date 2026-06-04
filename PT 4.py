# Phân tích thiết kế hàm
# Hàm display_records(records)
# Input: records (List chứa các chuỗi hồ sơ bệnh án)
# Output: None
# Luồng xử lý:
# Kiểm tra danh sách rỗng
# Duyệt từng hồ sơ
# Dùng .split('-') tách thông tin
# In dữ liệu ra màn hình

# Hàm find_patient_index(records, patient_id)
# Input:
# records: List hồ sơ
# patient_id: Mã bệnh nhân
# Output: index hoặc -1
# Luồng xử lý:
# Chuẩn hóa mã BN bằng .strip().upper()
# Duyệt danh sách
# Dùng .startswith() kiểm tra mã
# Nếu tìm thấy trả về vị trí
# Không có trả về -1

# Hàm add_patient(records)
# Input: records
# Output: None
# Luồng xử lý:
# Nhập thông tin bệnh nhân
# Chuẩn hóa chuỗi:
# .upper()
# .title()
# .capitalize()
# .replace('-', ' ')
# Kiểm tra trùng mã
# Kiểm tra năm sinh hợp lệ
# Dùng '-'.join() ghép thành chuỗi
# Thêm vào danh sách bằng .append()

# Hàm update_diagnosis(records)
# Input: records
# Output: None
# Luồng xử lý:
# Nhập mã BN
# Tìm bệnh nhân bằng find_patient_index()
# .split('-') tách chuỗi
# Cập nhật chẩn đoán mới
# .join() ghép lại chuỗi
# Gán đè vào list

# Hàm generate_age_report(records)
# Input: records
# Output: None
# Luồng xử lý:
# Duyệt danh sách
# Tách năm sinh
# Tính tuổi
# Phân loại:
# Trẻ em
# Trưởng thành
# Người cao tuổi
# In thống kê

# Hàm main()
# Input: Không có
# Output: Điều hướng chương trình
# Luồng xử lý:
# Hiển thị menu
# Nhận lựa chọn
# Gọi hàm tương ứng bằng match-case
# Lặp bằng while True


patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


# Helper Function
def find_patient_index(records, patient_id):
    patient_id = patient_id.strip().upper()

    for i, record in enumerate(records):
        if record.startswith(patient_id + "-"):
            return i

    return -1


# Chức năng 1
def display_records(records):

    if records == []:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")

    for i, record in enumerate(records, start=1):

        patient = record.split("-")

        print(f"{i}. [{patient[0]}] {patient[1]:<18} | 'Năm sinh': {patient[2]} | 'Chẩn đoán': {patient[3]}")

    print("--------------------------------------------------------------------------")


# Chức năng 2
def add_patient(records):

    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ").strip().replace("-", " ").title()

    current_year = 2026

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if (birth_year.isdigit() and 1900 <= int(birth_year) <= current_year):
            break

        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán: ").strip().replace("-", " ").capitalize()

    new_record = "-".join([
        patient_id,
        patient_name,
        birth_year,
        diagnosis
    ])

    records.append(new_record)

    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu được lưu là:")
    print(new_record)


# Chức năng 3
def update_diagnosis(records):

    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    patient = records[index].split("-")

    print(f"\nTìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ").strip().replace("-", " ").capitalize()

    patient[3] = new_diagnosis

    updated_record = "-".join(patient)

    records[index] = updated_record

    print("\nCập nhật chẩn đoán thành công!")
    print("Dữ liệu mới được lưu:")
    print(updated_record)


# Chức năng 4
def generate_age_report(records):

    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")

    child = 0
    adult = 0
    elderly = 0

    current_year = 2026

    for record in records:
        patient = record.split("-")

        age = current_year - int(patient[2])

        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            elderly += 1

    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
    print("--------------------------------------")


def main():
    while True:
        try:
            choice = int(input("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
==================================================
Chọn chức năng (1-5): """))
            print()
        except:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        match choice:
            case 1:
                display_records(patient_records)

            case 2:
                add_patient(patient_records)

            case 3:
                update_diagnosis(patient_records)

            case 4:
                generate_age_report(patient_records)

            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()