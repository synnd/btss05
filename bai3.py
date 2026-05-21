# INPUT : 
# room_count : số lương phòng họp
# rows : số hàng
# seats : số cột
# output : Sơ đồ vẽ bằng kí tự *

# Giai pháp :
# sử dụng if else để kiểm tra từng bẫy dữ liệu
# bẫy 1 : kiểm tra số lượng phòng phải >0 , nếu <=0 thì kết thúc chương trình
# bẫy 2 :kiểm tra số hàng và số ghế phải lơn hơn 0 , nếu <0 0 thì bỏ qua phòng đó và sang phòng tiếp thep
# bấy 3 : kiểm tra số hàng ghế và số ghế, nếu > 10 thì thoát chương trình

# BẮT ĐẦU
#     Nhập room_count (Số lượng phòng)
    
#     NẾU room_count <= 0 
#     KẾT THÚC 

#       Nếu room_count >0 thì chạy vòng lặp
#     VÒNG LẶP i CHẠY TỪ 0 ĐẾN room_count-1:
#         In ra "--- Nhập dữ liệu cho phòng học thứ i +1 ---"
#         Nhập rows 
#         Nhập seats 

            # kiểm tra
#         Nếu rows > 10 or seats > 10 thì
#             in lỗi và thoát chương trình
#         
#         nếu rows <= 0 HOẶC seats <= 0 THÌ
#             in lỗi, thoát vòng lặp hiện tại, chạy qua phòng khác
#         Nếu hợp lệ
#          Vẽ sơ đồ chỗ ngồi của phòng i

#          in ra "Sơ đồ chỗ ngồi phòng thứ i:"
#         for row CHẠY TỪ 0 tới rows-1:
#             for seat CHẠY TỪ 0 tới seats-1:
#               in ra các dấu sao tương ứng 
#          Két thúc các vòng lặp  in dấu sao
#    KẾT THÚC FOR ngoài cùng   
# KẾT THÚC

# Nhập số lượng phòng học cần kiểm tra
room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")
else:
    for i in range(room_count):
        print(f"\n--- Nhập thông tin cho phòng học thứ {i+1} ---")
        
        rows = int(input("Nhập số hàng ghế: "))
        seats = int(input("Nhập số ghế trên mỗi hàng: "))
        
        if rows > 10 or seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
            
        if rows <= 0 or seats <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
            
        print(f"Sơ đồ chỗ ngồi phòng thứ {i+1}:")
        for r in range(rows):
            for s in range(seats):
                print("*", end="")  
            print()
            
    