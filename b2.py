# code cũ

# print("---- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ----")
# name_patient = input("Nhập tên bệnh nhân : ")
# weight = input("Nhập cân nặng bệnh nhân : ")

# print("---- KIỂM TRA DỮ LIỆU LƯU TRỮ ----")
# print("Bệnh nhân : ", name_patient)
# print("Cân nặng đã nhập : ", weight)

# # Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
# print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight))

# phân tích lỗi
# Lỗi nằm ở chỗ hàm input() trong Python luôn trả về chuỗi (string), dù người dùng nhập số.
# Vì vậy, khi điều dưỡng nhập 65.5, chương trình lưu "65.5" thay vì 65.5.

print("---- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ----")
name_patient = input("Nhập tên bệnh nhân : ")
# Ép từ str sang float
weight = float(input("Nhập cân nặng bệnh nhân (kg) : "))

print("---- KIỂM TRA DỮ LIỆU LƯU TRỮ ----")
print("Bệnh nhân :", name_patient)
print("Cân nặng đã nhập :", weight)
# Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là :", type(weight))
