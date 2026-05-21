
# Vì sao cách duyệt này khiến báo cáo không gom dữ liệu theo từng chi nhánh?
#Lí do : bởi vòng lặp tháng ở bên ngoài, vòng lặp chi nhánh ở bên trong
# ví dụ : chương trình sẽ đi qau tháng 1, bắt nhập / in ra dữ liệu tất cả các chi nhánh trong tháng 1
# rồi mới sang các tháng tiếp theo ==> dữ liệu gom theo tháng chứ không gom theo chi nhánh

# Vòng lặp ngoài nên duyệt theo chi nhánh
# vòng lặp trong nên duyệt theo tháng

# code sửa
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

print("\n--- Bắt đầu nhập và in báo cáo ---")

# Duyệt vòng lặp chi nhanh ngoài, tháng bên trogn
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        print(f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")
    print()
     
    
# print("----Báo cáo doanh thu các chi nhánh----")
# for branch in range(1, branch_count + 1):
#     for month in range(1, month_count + 1):
        
#         print()
    