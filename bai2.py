# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Sử dụng .copy() để tạo một bản sao độc lập, cắt đứt tham chiếu bộ nhớ
    new_prescription = old_prescription.copy()
    
    # Cập nhật chuỗi mới vào lại đúng vị trí index 0 của List
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    # Thêm thuốc mới cho ngày hôm nay (chỉ ảnh hưởng đến bản sao)
    new_prescription.append("Oresol")
    
    return new_prescription

# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)

# In kết quả kiểm tra
print(f"Đơn thuốc hôm qua: {yesterday_prescription}" )
print(f"Đơn thuốc hôm nay: {today_prescription}")