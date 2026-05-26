order_list = ["GE001", "GE002", "GE003"]
while True: 
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    try:
        choose = int(input("Mời bạn chọn chức năng: "))
    except ValueError:
        print("Lỗi, lựa chọn không hợp lệ")
        continue
    if choose == 1:
        print(f"Danh sách đơn hàng là: {order_list}")
    elif choose == 2:
        new_prd = input("Nhập mã đơn hàng mới: ").strip().upper()
        order_list.append(new_prd)
        print(f"Danh sách đơn hàng sau khi thêm là: {order_list}")
    elif choose == 3:
        delete_prd = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
        if delete_prd == "":
            print("Mã đơn hàng không được để trống")
        elif delete_prd not in order_list:
            print("Đơn hàng bạn cần xóa không tồn tại ")
        elif delete_prd in order_list:
            order_list.remove(delete_prd)
            print(f"Danh sách sau khi xóa là: {order_list}")
            print("Đã xóa thành công")
    elif choose == 4:
        print("Thoát chương trình......")
        break