print("===== HỆ THỐNG NHẬP LIỆU NHÂN SỰ =====")

for employee_number in range(1, 4):

    print(f"\n----- Nhập thông tin nhân viên số {employee_number} -----")

    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")

    if employee_id == "" or employee_id.isspace() or employee_name == "" or employee_name.isspace():
        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!")
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.")

    else:
        print("\n------HỒ SƠ NHÂN SỰ -------")
        print("Mã nhân viên :", employee_id)
        print("Họ và tên    :", employee_name)
        print("Phòng ban    :", department)
        print("---------------------------")

print("\nĐã hoàn tất quy trình nhập liệu cho 3 nhân viên!")