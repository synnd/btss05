employee_number = int(input("Nhập số lượng nhân viên viên : "))
message=''
for emp in range(employee_number):
    employee_name = input(f"Nhập tên nhân viên {emp+1} : ")
    working_days = int(input("Nhập số lượng ngày làm : "))
    
    if working_days< 0 or working_days > 22:
        print("Dữ liệu không hợp lệ!!!")
        print()
        continue
    elif working_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng!!!")
        print()
        continue
    
    if working_days >=18 :
        message="Làm việc chăm chỉ"
    elif working_days<10:
        message="Làm việc ít"
    else : 
        message="Làm việc bình thường"
        
    print(f"{employee_name}: ",end="")
    for i in range(working_days):
        print(f"*",end='')
        
    print(f"\n{message}")
    print()