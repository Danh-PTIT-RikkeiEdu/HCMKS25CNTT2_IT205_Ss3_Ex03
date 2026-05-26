for i in range(1, 4):
    print(f"Nhập thông tin nhân viên thứ {i}");
    code_employee = input("Mã nhân viên: ");
    full_name = input("Họ và tên: ");
    deparment = input("Phòng ban công tác: ");

    if (len(code_employee) == 0 or len(full_name) == 0 or " " in code_employee or " " in full_name):
        print("Dữ liệu tên hoặc mã nhân viên không hợp lệ! Đã hủy bỏ tạo hồ sợ cho nhân viên này.\n")
    else:
        print("\n-- Phiếu Hồ sơ Điện tử --");
        print(f"Mã Nhân Viên: {code_employee}");
        print(f"Họ và tên: {full_name}");
        print(f"Phòng ban công tác: {deparment}");
        print("-------------------------\n");

# Đầu vào (Input)
# code_employee (Mã nhân viên): Kiểu chuỗi ký tự (string).
# full_name (Họ và tên): Kiểu chuỗi ký tự (string).
# deparment (Phòng ban công tác): Kiểu chuỗi ký tự (string).

# Đầu ra (Output)
# Trường hợp dữ liệu không hợp lệ: Xuất ra thông báo lỗi dạng chuỗi ký tự:
# "Dữ liệu tên hoặc mã nhân viên không hợp lệ! Đã hủy bỏ tạo hồ sợ cho nhân viên này."
# Trường hợp dữ liệu hợp lệ: Xuất ra một cấu trúc văn bản mô phỏng "Phiếu Hồ sơ Điện tử" 
# hiển thị chi tiết các thông tin đã nhập