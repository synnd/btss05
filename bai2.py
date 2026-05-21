branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của môi chi nhánh: "))
total_students = 0
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
    print(f"Chi nhánh {branch}: {total_students} học viên")
    total_students=0
    
    
# Lỗi ở đây là biến tính tổng được để trong vòng lặp trong
# dẫn đến việc chi nhánh 1 cộng đúng 83 học viên
# nhưng khi cộng đến chi nhánh 2 (60) , hệ thống sẽ lấy 83 + 60 = 143 học viên 
# rồi cứ như thể cộng tiếp dẫn đến việc các chi nhánh sau sẽ bị sai lệch

# Cách giải quyết: kkhi tính toán và in xong tổng kết quả ta sẽ cập nhật lại biến total_students=0