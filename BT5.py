while True:
    choice = int(input("==== MENU ====\n"
      "1. Nhập dữ liệu và xem báo cáo thống kê\n"
      "2. Xem hướng dẫn sử dụng \n"
      "3. Thoát chương trình\n"
      "Nhập lựa chọn: "
      ))
    match choice:
        case 1:
            maxvalue = 0
            under_10_list = ""
            is_correct = False
            amount_of_branch = int(input("Nhập số lượng chi nhánh: "))
            amount_of_class = int(input("Nhập số lượng lớp học: "))
            for i in range(1,amount_of_branch+1):
                count_student = 0
                print(f"Chi nhánh {i}: ")
                for j in range(1,amount_of_class+1):
                    while is_correct == False:
                        amount_of_student = int(input(f"Nhập số lượng học viên lớp {j}: "))
                        if amount_of_student < 0: 
                            print("Số học viên của một lớp không thể là số âm.")
                        
                        else:
                            if amount_of_student < 10:
                                under_10_list+=f"Chi nhánh {i} - Lớp {j}\n"
                            count_student+=amount_of_student
                            is_correct = True
                            print("\n")
                    is_correct = False
                print(f"Chi nhánh {i} có: {count_student} học viên")
                print("\n")
                if maxvalue < count_student:
                    maxvalue = count_student
                    maxbranch = i
            print(f"Chi nhánh có tổng số học viên cao nhất: {maxbranch}")
            print("\n")
            if under_10_list.strip() == "":
                print("Không có lớp nào dưới 10 học viên")
            else:
                print(under_10_list)
                    
        case 2:
            print("Số học viên của một lớp không thể là số âm.\n"
                  "Nếu người dùng nhập lựa chọn không nằm trong khoảng từ 1 đến 5, hệ thống không được dừng chương trình và phải nhập lại các lựa chọn khác.\n"
                  "Khi kiểm tra lớp có sĩ số thấp, nếu toàn bộ lớp đều có từ 10 học viên trở lên, hệ thống cần thông báo rõ ràng\n"
                  "Tất cả dữ liệu đưa vào sẽ là số nguyên"
                  )
        case 3:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")