num_rooms = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if num_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")

else:
    for room_index in range(1, num_rooms + 1):
        print("\n--- Nhập thông tin cho phòng học thứ", room_index, "---")
        
        num_rows = int(input("Nhập số hàng ghế: "))
        num_seats = int(input("Nhập số ghế trên mỗi hàng: "))

        if num_rows > 10 or num_seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        if num_rows <= 0 or num_seats <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue 

        print("Sơ đồ chỗ ngồi của phòng học thứ", room_index, ":")

        for row in range(num_rows):
            for seat in range(num_seats):
                print("*", end="")
            print()


# START
#     Nhập num_rooms
    
#     // Bẫy 1
#     Nếu num_rooms <= 0 thì:
#         In "Số lượng phòng học không hợp lệ. Chương trình kết thúc"
#     Ngược lại:
#         Vòng lặp room_index từ 1 đến num_rooms:
#             Nhập num_rows, num_seats
            
#             // Bẫy 3
#             Nếu num_rows > 10 hoặc num_seats > 10 thì:
#                 In "Phòng quá lớn. Dừng nhập dữ liệu"
#                 BREAK (Thoát vòng lặp phòng)
                
#             // Bẫy 2
#             Nếu num_rows <= 0 hoặc num_seats <= 0 thì:
#                 In "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
#                 CONTINUE (Chuyển sang phòng tiếp theo)
                
#             // In sơ đồ
#             In "Sơ đồ chỗ ngồi..."
#             Vòng lặp row từ 1 đến num_rows:
#                 Vòng lặp seat từ 1 đến num_seats:
#                     In "*" (không xuống dòng)
#                 In xuống dòng