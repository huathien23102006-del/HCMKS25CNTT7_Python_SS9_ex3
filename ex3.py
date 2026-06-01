# 1. Phân tích Input / Output
# Input
# Danh sách ban đầu
# order_list = ["GE001", "GE002", "GE003"]

# Kiểu dữ liệu:

# list[str]
# Dữ liệu người dùng nhập
# Lựa chọn menu:
# 1, 2, 3, 4

# Kiểu dữ liệu:

# str -> int
# Mã đơn hàng mới:
# "ge004"

# Kiểu dữ liệu:

# str
# Mã đơn hàng cần xóa:
# "GE002"

# Kiểu dữ liệu:

# str
# Output
# Hiển thị danh sách
# Danh sách đơn hàng hiện tại:
# 1. GE001
# 2. GE002
# 3. GE003
# Thêm thành công
# Đã thêm đơn hàng GE004 thành công!
# Xóa thành công
# Đã xóa đơn hàng GE002 thành công!
# Không tìm thấy đơn hàng
# Không tìm thấy mã đơn hàng cần xóa!
# Sai lựa chọn
# Lựa chọn không hợp lệ, vui lòng nhập lại!
# Thoát
# Thoát chương trình.
# 2. Đề xuất giải pháp

# Sử dụng:

# Hiển thị danh sách
# for

# để duyệt từng đơn hàng.

# Thêm đơn hàng

# Chuẩn hóa dữ liệu:

# order_code = input(...).strip().upper()

# Sau đó:

# order_list.append(order_code)
# Xóa đơn hàng

# Chuẩn hóa:

# order_code = input(...).strip().upper()

# Kiểm tra:

# if order_code in order_list:

# Xóa:

# order_list.remove(order_code)
# Kiểm tra menu

# Dùng:

# choice.isdigit()

# để tránh lỗi khi người dùng nhập chữ.

# Ví dụ:

# abc

# không được phép.

# Vòng lặp chương trình

# Dùng:

# while True:

# Lặp menu cho đến khi người dùng chọn:

# 4

# thì:

# break
# 3. Thiết kế thuật toán (Pseudocode)
# Khởi tạo danh sách đơn hàng

# Lặp vô hạn

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn không phải số
#         Thông báo lỗi
#         Quay lại menu

#     Chuyển sang số nguyên

#     Nếu lựa chọn = 1
#         Nếu danh sách rỗng
#             Thông báo danh sách trống
#         Ngược lại
#             Hiển thị toàn bộ đơn hàng

#     Nếu lựa chọn = 2
#         Nhập mã đơn hàng
#         Chuẩn hóa bằng strip() và upper()
#         Thêm vào cuối danh sách
#         Thông báo thành công

#     Nếu lựa chọn = 3
#         Nhập mã cần xóa
#         Chuẩn hóa bằng strip() và upper()

#         Nếu tồn tại trong danh sách
#             Xóa đơn hàng
#             Thông báo thành công
#         Ngược lại
#             Thông báo không tìm thấy

#     Nếu lựa chọn = 4
#         Thông báo thoát
#         Kết thúc chương trình

#     Nếu lựa chọn khác 1-4
#         Thông báo lỗi
# (2) Source Code Python Hoàn Chỉnh
# Danh sách đơn hàng ban đầu
order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    # Kiểm tra nhập menu hợp lệ
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    # Chức năng 1
    if choice == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    # Chức năng 2
    elif choice == 2:
        new_order = input("Nhập mã đơn hàng mới: ").strip().upper()

        if new_order == "":
            print("Mã đơn hàng không được để trống!")
        else:
            order_list.append(new_order)
            print(f"Đã thêm đơn hàng {new_order} thành công!")

    # Chức năng 3
    elif choice == 3:
        order_code = input(
            "Nhập mã đơn hàng cần xóa: "
        ).strip().upper()

        if order_code in order_list:
            order_list.remove(order_code)
            print(f"Đã xóa đơn hàng {order_code} thành công!")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")

    # Chức năng 4
    elif choice == 4:
        print("Thoát chương trình.")
        break

    # Trường hợp ngoài 1-4
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")