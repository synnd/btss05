is_check = True;
check_fewer_10_trainees = True
total_trainees = 0;
max_trainees=0
while is_check:
    print("""
        ------MENU------- 
        1. Nhập dữ liệu và xem báo cáo thống kê
        2. Xem hướng dẫn sử dụng
        3. Thoát chương trình  
        """)
    choice = int(input("Nhập lựa chọn : "))
    
    match choice:
        case 1 :
            number_branch = int(input("Nhập số lượng chi nhánh : "))
            number_class = int(input("Nhập số lượng lớp học: "))
            for i in range(number_branch):
                print(f"--Chi nhánh {i+1}---")
                for j in range(number_class):
                    trainees = int(input(f"Nhập số lượng học viên lớp {j+1}: "))
                    while trainees < 0 :
                        print("Số học viên không hợp lệ: ")
                        trainees = int(input(f"Nhập số lượng học viên đi học của lớp {j+1}: "))
                    message= "Không có lớp nào dưới 10 học viên" if trainees > 10 else "Có lớp dưới 10 học sinh" 
                    total_trainees += trainees
                    if j == 0:
                        max_trainees = trainees
                        class_max_trainees = j + 1
                    else:
                        if max_trainees < trainees:
                            max_trainees= trainees
                            class_max_trainees = j + 1
                print(f"Chi nhánh {i+1} : {total_trainees} học viên")
                print(f"Lớp có tổng số học sinh cao nhất: {class_max_trainees}")
                print(f"{message}")   
                total_trainees = 0      
        case 2:
            print()
        case 3: 
            print("Thoát chương trình")
            is_check= False
        case _ :
            print("Lựa chọn không hợp lệ!")
                