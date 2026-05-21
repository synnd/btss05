number_branches = int(input("Nhấp số lượng chi nhánh : "))

for i in range(number_branches):
    print(f"Chi nhánh {i+1} : ")
    for j in range(2):
        trainees = int(input(f"Nhập số lượng học viên đi học của lớp {j+1}: "))
        while trainees < 0 :
            print("Số học viên không hợp lệ: ")
            trainees = int(input(f"Nhập số lượng học viên đi học của lớp {j+1}: "))

        if trainees ==0 : 
            print("Lớp vắng toàn bộ . Bỏ qua kiểm tra trạng thái.")
            continue
        elif trainees >= 20:
            message="Lớp học ổn định"
        elif trainees < 20:
            message="Lớp cần được nhắc nhở theo dõi" 
        print(f"Chi nhánh {i+1} - Lớp {j+1} : {message}")
print("Kết thúc chương trình")
# input :
#     number_branches : số lượng chi nhánh : int 
#     trainees : số lượng học viên : int
# output :
#     thông báo đánh giá trạng thái của lớp đó
    
# đề xuát giải pháp :
#     sử dụng vòng lặp for bên ngoài để duyệt qua tất cả các chi nhánh mà người dùng nhập
#     sử dụng tiếp vòng for bên trong để nhập số lượng học viên cho 2 lớp
#     dùng vòng lặp while để kiểm tra dữ liệu người dùng nhập vào : nếu số học viên < 0 thì yêu cầu nhập lại đến khi đúng
#     sử dùng các câu lệnh if elif else để kiểm tra số học viên từ đó in ra thông báo trạng thái hợp lệ
# Luồng thực thi chương trình
#     bắt đầu
#         nhận vao số lượng chi nhánh
#         bắt đầu vòng for ngoài duyệt qua từng chi nhánh
#         in ra chi nhánh ...
#             bắt đầu vòng for trong để duyệt qua 2 lớp
#             nhận số lượng học viên từ input
#             bắt đầu vòng while kiểm tra số lượng học viên, nếu <0 thì yêu cầu nhập lại đến khi đúng
#             sau khi số học viên hợp lệ , sử dụng if để kiểm tra số học viên
#             nếu học viên =0 thì in ra lớp vắng và thoát vòng lặp chạy sang lớp kahcs
#             nêu học viên >= 20 thì lưu trạng thái là :"Lớp học ổn định"
#             nếu học viên <20 thì lưu trạng thái là :"Lớp cần được nhắc nhở theo doi"
            
#             kiểm tra hoàn tất thì in ra thông báo chi tiết về 
#             Chi nhánh - Lớp - Trạng thái lớp
# Kết thúc chương trình
            