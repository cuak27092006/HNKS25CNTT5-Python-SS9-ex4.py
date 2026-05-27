order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn: ").strip()

    match lua_chon:

        case "1":

            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")

            else:
                print("\nDanh sách đơn hàng hiện tại:")

                for i in range(len(order_list)):

                    print(str(i + 1)+ ". "+ order_list[i])

        case "2":

            while True:

                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                chon = input("Nhập lựa chọn: ").strip()

                match chon:

                    case "1":

                        ma_don = input("Nhập mã đơn hàng: ")
                        trang_thai = input("Nhập trạng thái: ")
                        ma_don = (ma_don.strip().upper())
                        trang_thai = (trang_thai.strip().upper())
                        don_hang = (ma_don+ " - "+ trang_thai)
                        order_list.append(don_hang)
                        print("Thêm thành công")

                    case "2":

                        vi_tri = input("Nhập vị trí cần sửa: ")

                        if (not vi_tri.isdigit()):
                            print("Vị trí không hợp lệ!")
                            continue

                        vi_tri = (int(vi_tri)- 1)

                        if (vi_tri < 0 or vi_tri >= len(order_list)):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            continue

                        ma_don = input("Mã mới: ")
                        trang_thai = input("Trạng thái mới: ")
                        ma_don = (ma_don.strip().upper())
                        trang_thai = (trang_thai.strip().upper())
                        order_list[vi_tri] = (ma_don+ " - "+ trang_thai)
                        print("Cập nhật thành công")

                    case "3":

                        vi_tri = input("Nhập vị trí cần xóa: ")

                        if (not vi_tri.isdigit()):
                            print("Vị trí không hợp lệ!")
                            continue

                        vi_tri = (int(vi_tri)- 1)
                        if (vi_tri < 0 or vi_tri >= len(order_list)):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            continue

                        da_xoa = (order_list.pop(vi_tri))

                        print("Đã xóa:",da_xoa)

                    case "4":

                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        case "3":

            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0

            for don in order_list:
                trang_thai = (don.split(" - ")[1])

                match trang_thai:

                    case "PENDING":
                        pending += 1

                    case "DELIVERING":
                        delivering += 1

                    case "COMPLETED":
                        completed += 1

                    case "CANCELLED":
                        cancelled += 1

            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            print("PENDING:",pending)
            print("DELIVERING:",delivering)
            print("COMPLETED:",completed)
            print("CANCELLED:",cancelled)
            print("Tổng số đơn hàng:",len(order_list))

        case "4":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue