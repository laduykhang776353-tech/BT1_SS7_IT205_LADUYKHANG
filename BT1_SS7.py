# student_name = " nguYEn vAn a "
# student_code = " rk-001-python "
# email = " Student01@GMAIL.COM "

# student_name.strip()
# student_name.title()

# student_code.strip()
# student_code.upper()

# email.strip()
# email.lower()

# print (f'Họ tên: {student_name}')
# print (f'MÃ học viên: {student_code}')
# print (f'Email: {email}')

# 1. Vì các phương thức xử lý chuỗi trong Python như strip(), title(), upper(), lower()
# không thay đổi chuỗi gốc -> Chúng sẽ tạo ra một chuỗi mới sau khi xử lý
# 2. Vì sao student_name.title() không tạo ra "Nguyen Van A"
# Vì sau khi gọi: kết quả không được lưu lại vào biến student_name

# 3. upper() trả về chuooic mới nhưng chưa gán lại 
# 4. vì sao email.lower() không làm email chuyển thành chưc thường
# Do chưa gán lại giá trị sau khi dùng lower()

# Code chuẩn
 
student_name = " nguYEn vAn a "
student_code = " rk-001-python "
email = " Student01@GMAIL.COM "

# chuẩn hóa dữ liệu
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print (f'Họ và tên: {student_name}')
print (f'Mã học viên: {student_code}')
print (f'Email: {email}')
