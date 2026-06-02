# Bài tập Python
# insert(0, value) -> chèn phần tử vào đầu list
# Sau khi insert:
# ['GE100-FAST', 'GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']

# express_orders[1] sửa nhầm vì sau khi insert,
# các phần tử cũ bị dời sang phải

# "GE102-WRONG" lúc này nằm ở index 2

# pop(3) không xóa đúng vì xóa theo vị trí
# index 3 hiện tại là "GE103-CANCEL" chỉ đúng tạm thời,
# dễ sai nếu dữ liệu thay đổi

# Muốn xóa đúng nên dùng:
# express_orders.remove("GE103-CANCEL")

# pop() không truyền index -> lấy phần tử cuối list

# current_order = express_orders.pop()
# lấy sai vì lấy "GE104" thay vì đơn đầu tiên

# Muốn lấy đơn đầu tiên:
# current_order = express_orders.pop(0)

# Cần sửa:
# express_orders[1] -> express_orders[2]
# express_orders.pop(3) -> remove("GE103-CANCEL")
# express_orders.pop() -> express_orders.pop(0)

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới
express_orders.append("GE104")

# Chèn đơn hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng
express_orders[2] = "GE102-UPDATED"

# Xóa đơn bị hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn đầu tiên để giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)