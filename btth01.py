inventory_stock = 100
total_revenue = 0.0

def main():
    """
    Luồng điều khiển chính của hệ thống TechStore.
    Hiển thị giao diện CLI menu và điều hướng người dùng đến các chức năng.
    """
    while True:
        print("========== TECHSTORE MANAGEMENT SYSTEM ==========\n"
            "1. Nhập thêm hàng vào kho\n"
            "2. Bán hàng (Tính toán hóa đơn)\n"
            "3. Xem báo cáo tổng quan\n"
            "4. Thoát chương trình\n"
            "=================================================")
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                add_stock()
            case "2":
                process_sale(inventory_stock)
            case "3":
                print_report(inventory_stock, total_revenue)
            case "4":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")

def add_stock():
    """
    Chức năng 1: Nhập thêm số lượng hàng vào kho.
    Yêu cầu người dùng nhập số lượng, kiểm tra tính hợp lệ và cập nhật trực tiếp vào kho toàn cục.
    
    Tham số: Không có
    Trả về: None
    """
    global inventory_stock
    print("--- NHẬP HÀNG ---")
    while True:
        try:
            amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
            if amount <= 0:
                print("Số lượng sản phẩm không hợp lệ. Nhập lại!")
                continue
            else:
                break
        except ValueError:
            print("Nhập sai dữ liệu. Vui lòng nhập lại!")

    print(f"Đã nhập thành công {amount} sản phẩm.")
    inventory_stock += amount
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(inventory_stock):
    """
    Chức năng 2: Kiểm tra tồn kho và điều phối luồng bán hàng.
    Nếu kho đủ hàng, tiến hành gọi hàm calculate_final_price để xử lý hóa đơn.
    
    Tham số:
        inventory_stock (int): Số lượng hàng tồn kho hiện tại được truyền vào để kiểm tra.
    Trả về:
        None
    """
    print("--- BÁN HÀNG ---")

    while True:
        try:
            quantity = int(input("Nhập số lượng mua: "))
            if quantity <= 0:
                print("Số lượng sản phẩm mua không hợp lệ. Nhập lại!")
                continue
            else:
                break
        except ValueError:
            print("Nhập sai dữ liệu. Vui lòng nhập lại!")
            
    while True:
        try:
            price = float(input("Nhập đơn giá: "))
            if price <= 0:
                print("Giá sản phẩm mua không hợp lệ. Nhập lại!")
                continue
            else:
                break
        except ValueError:
            print("Nhập sai dữ liệu. Vui lòng nhập lại!")  
            
    if inventory_stock < quantity:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")    
    else:
        calculate_final_price(quantity, price)

def calculate_final_price(quantity, price):
    """
    Hàm tính toán chi phí chi tiết hóa đơn (Áp dụng chiết khấu 10% nếu tổng tiền >= 1000 và 8% thuế VAT).
    Thực hiện trừ kho vật lý và ghi nhận doanh thu vào biến toàn cục.
    
    Tham số:
        quantity (int): Số lượng sản phẩm khách hàng mua.
        price (float): Đơn giá gốc của một sản phẩm.
    Trả về:
        float: Tổng số tiền cuối cùng khách hàng phải thanh toán (final_total).
    """
    global inventory_stock, total_revenue
    total_pay = quantity * price
    discount = 0.0
    
    if total_pay >= 1000:
        discount = total_pay * 0.1
        
    vat = (total_pay - discount) * 0.08
    final_total = total_pay - discount + vat

    inventory_stock -= quantity
    total_revenue += final_total

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")        
    print(f"Tạm tính: ${total_pay:.1f}")
    print(f"Giảm giá (10%): ${discount:.1f}")
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")
    print("Đã bán thành công!")
    return final_total

def print_report(inventory_stock, total_revenue):
    """
    Chức năng 3: Xem báo cáo tổng quan tình hình kinh doanh của TechStore.
    Đọc và hiển thị dữ liệu thời gian thực từ kho hàng và tổng doanh thu tích lũy.
    
    Tham số:
        inventory_stock (int): Số lượng hàng tồn kho tại thời điểm xem báo cáo.
        total_revenue (float): Tổng doanh thu tích lũy tại thời điểm xem báo cáo.
    Trả về:
        None
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

main()