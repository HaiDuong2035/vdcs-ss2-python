# Input: Tên và tuổi của bệnh nhân
# Output: Thông báo lỗi / Phiếu khám bệnh

# Giải pháp: Dùng if - else
# if kiểm tra điều kiện
# Sau khi kiểm tra điều kiện và dữ liệu bất hợp lý thì in ra thông báo lỗi
# Sau khi kiểm tra điều kiện và dữ liệu hợp lý thì chạy tiếp elif hoặc else để in phiếu khám bệnh phù hợp

full_name = input('Nhập tên bệnh nhân: ')
age = int(input('Nhập tuổi: '))

if full_name.strip() == '' or age < 0 or age > 150:
    print('LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!')

elif age < 6:
    print(f'''
Tên: {full_name}
Tuổi: {age}
ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.
    ''')

elif age > 80:
    print(f'''
Tên: {full_name}
Tuổi: {age}
ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.
    ''')

else:
    print(f'''
Tên: {full_name}
Tuổi: {age}
KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.
    ''')