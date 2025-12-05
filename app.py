# Tình huống: Giả sử phương thức thanh toán được lưu trong một biến
selected_payment_method = "Credit Card"  # hoặc "COD", "Bank Transfer", v.v.
available_methods = ["Credit Card", "PayPal", "COD", "Bank Transfer"]

def test_payment_method_selected(method, valid_methods):
    """Kiểm tra xem phương thức thanh toán có hợp lệ không."""
    assert method is not None, "Lỗi: Phương thức thanh toán chưa được chọn."
    assert method in valid_methods, f"Lỗi: Phương thức '{method}' không hợp lệ."
    print("✅ AC 1: Phương thức thanh toán đã được chọn và hợp lệ.")

# Chạy kiểm tra
test_payment_method_selected(selected_payment_method, available_methods)
#thien da thay doi