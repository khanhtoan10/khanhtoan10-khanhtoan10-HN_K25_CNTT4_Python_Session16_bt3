def validate_gender(gender_input):
    """Kiểm tra giới tính hợp lệ."""
    gender = gender_input.strip().lower()
    return gender in ["nam", "nu"]

def find_patient_index(patient_list, patient_id):
    """Tìm chỉ mục bệnh nhân theo mã, không phân biệt hoa thường."""
    target_id = patient_id.strip().upper()
    for i, p in enumerate(patient_list):
        if p[0].upper() == target_id:
            return i
    return -1

def display_patients(patient_list):
    """Hiển thị danh sách bệnh nhân."""
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for i, p in enumerate(patient_list, 1):
        print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

def add_patient(patient_list):
    """Thêm bệnh nhân mới vào hệ thống."""
    mabn = input("Nhập mã bệnh nhân: ").strip().upper()
    if not mabn:
        print("Mã bệnh nhân không được để trống!"); return
    if find_patient_index(patient_list, mabn) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!"); return

    tenbn = input("Nhập tên bệnh nhân: ").strip()
    if not tenbn:
        print("Tên bệnh nhân không được để trống!"); return
    tenbn = tenbn.title()

    gioitinh = input("Nhập giới tính Nam/Nu: ").strip()
    while not validate_gender(gioitinh):
        gioitinh = input("Giới tính không hợp lệ, vui lòng nhập lại (Nam/Nu): ").strip()
    gioitinh = gioitinh.capitalize()

    chandoan = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    
    patient_list.append([mabn, tenbn, gioitinh, chandoan])
    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    """Cập nhật chẩn đoán bệnh theo mã BN."""
    mabn = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    idx = find_patient_index(patient_list, mabn)
    if idx == -1:
        print(f"Không tìm thấy hồ sơ mang mã {mabn}!")
        return
    
    print(f"Tìm thấy bệnh nhân: {patient_list[idx][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[idx][3]}")
    new_diag = input("Nhập chẩn đoán mới: ").strip().capitalize()
    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!"); return
    
    patient_list[idx][3] = new_diag
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    """Tìm kiếm bệnh nhân theo từ khóa bệnh."""
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    if not keyword:
        print("Từ khóa tìm kiếm không được để trống!"); return
    
    results = [p for p in patient_list if keyword.lower() in p[3].lower()]
    if not results:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        for i, p in enumerate(results, 1):
            print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")
    print(f"Có tổng cộng {len(results)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]
    
while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
=============================================
Nhập lựa chọn của bạn: """)
        
        if choice == '1': display_patients(patients)
        elif choice == '2': add_patient(patients)
        elif choice == '3': update_diagnosis(patients)
        elif choice == '4': search_by_disease(patients)
        elif choice == '5':
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

