'''
Input/Output
    Đầu vào:
        - mã bệnh nhân (str)
        - nhiệt độ cơ thể (float)
        - nhịp tim (int)
    Đầu ra:
        - hiển thị thông tin bệnh nhân
        - xác nhận kiểu dữ liệu chuẩn hóa

Giải pháp
cách 1: ép kiểu trực tiếp khi nhập
cách 2: nhập chuỗi rồi ép kiểu sau 

-> lựa chọn tốt nhất: cách 1 - ép kiểu trực tiếp khi nhập
Lý do: tốc độ nhập liệu nhanh, giảm thiểu sai sót, không cần thêm biến trung gian.

'''

# Triển khai code
print("--- HỆ THỐNG TIẾP NHẬN & CHUẨN HÓA SINH HIỆU ---")

# Nhập dữ liệu
patient_code = input("Nhập mã bệnh nhân (VD: BN1234): ")
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "))

# Xuất kết quả chuẩn hóa
print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân: {patient_code}")
print(f"Nhiệt độ cơ thể: {temperature} độ C")
print("⇒ Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print("⇒ Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))
print("----------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")