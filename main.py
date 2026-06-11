serial_code = []
list_vehicle = [f"{'STT':>5} | {'Thông tin phương tiện vận tại':>30} | {'ví dụ':>20}"]
list_information = [f"{'1':>5} | {'Mã định danh phương tiện':>30} | {input(serial_code):>20}"]

def list_team_car(Identifier):
    pass
def differen_index(total_km,theoretical_standards,r_fuel):
    theoretical_result = (total_km*theoretical_standards)/100
    differen_result = (r_fuel-theoretical_result)
def operating_status(status):
    pass
while True:
    print(f"1. Hiển thị danh sách đội xe")
    print(f"2. Bổ sung xe mới vào đội")
    print(f"3. Cập nhật ký hành trình")
    print(f"4. Xóa xe khỏi đội quản lý")
    print(f"5. Tìm kiếm phương tiền")
    print(f"6. Thống kê hiệu suất hạm đội")
    print(f"7. Phân loại hiệu suất tự động")
    print(f"8. Thoát chương trình")
    user_choice = (input("Mời bạn chọn tính năng(1-8): "))
    if user_choice == '8':
        break
    
    elif user_choice == '1':
        print(list_vehicle)
        print(list_information)
        
        
    
        