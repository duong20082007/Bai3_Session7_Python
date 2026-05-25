# Input
# Chuỗi thô raw_data chứa dữ liệu của nhiều nhân viên, ngăn cách nhau bởi dấu |. Trong mỗi nhân viên, các trường thông tin ngăn cách bằng dấu ;.
# Lựa chọn từ bàn phím của người dùng (từ 1 đến 4) để điều hướng Menu.
# Mã ID nhân viên nhập từ bàn phím để tìm kiếm.

# Output:
# Giao diện Menu điều khiển.
# Bảng danh sách nhân sự đã được làm sạch, định dạng chuẩn và căn lề ngay ngắn.
# Thông tin chi tiết của nhân viên khi tìm kiếm thành công, hoặc các thông báo lỗi 

# Giải pháp
# Xử lý String & Edge Cases:
# Dùng .split('|') và .split(';') để bóc tách chuỗi.
# Dùng .strip() để xóa mọi khoảng trắng thừa do người dùng nhập lộn xộn.
# Dùng .upper() cho ID và Phòng ban, .title() cho Họ tên.
# Làm sạch số điện thoại: Sử dụng kỹ thuật "".join(chuỗi.split("-")) để loại bỏ dấu gạch nối 

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match choice:
        case '1':
            print("DỮ LIỆU GỐC: ")
            print(raw_data)
            
        case '2':
            print("BÁO CÁO NHÂN SỰ")
            print(f"{'MÃ NV':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10}")
            print("-" * 64)
            
            employee_blocks = raw_data.split('|')
            for block in employee_blocks:
                parts = block.split(';')
                
                if len(parts) == 4:
                    emp_id = parts[0].strip().upper()
                    name = parts[1].strip().title()
                    department = parts[3].strip().upper()
                    
                    raw_phone = "".join(parts[2].strip().split("-"))
                    if raw_phone.isdigit():
                        phone = f"******{raw_phone[6:]}" 
                    else:
                        phone = "Invalid Format"
                        
                    print(f"{emp_id:<10} | {name:<20} | {phone:<15} | {department:<10}")
                    
        case '3':
            search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
            is_found = False
            
            employee_blocks = raw_data.split('|')
            
            for block in employee_blocks:
                parts = block.split(';')
                
                if len(parts) == 4:
                    emp_id = parts[0].strip().upper()
                    
                    if emp_id == search_id:
                        name = parts[1].strip().title()
                        department = parts[3].strip().upper()
                        
                        raw_phone = "".join(parts[2].strip().split("-"))
                        if raw_phone.isdigit():
                            phone = f"******{raw_phone[6:]}" 
                        else:
                            phone = "Invalid Format"
                            
                        print("KẾT QUẢ TÌM KIẾM")
                        print(f"Mã NV: {emp_id}")
                        print(f"Họ Tên: {name}")
                        print(f"SĐT: {phone}")
                        print(f"Phòng Ban: {department}")
                        
                        is_found = True
                        break 
                        
            if not is_found:
                print(f"Không tìm thấy nhân viên có mã: {search_id}")
                
        case '4':
            print("Thoát chương trình. Tạm biệt!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")