import logging

logging.basicConfig(
    filename = "momo_transactions.log",
    filemode = "a",
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

drink_menu = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []

class ItemNotFoundError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

def add_to_order(drink_code, quantity):
    drink_code = drink_code.strip().upper()

    if drink_code not in drink_menu:
        raise ItemNotFoundError(drink_code)

    if quantity <= 0:
        raise InvalidQuantityError(quantity)

    item_info = drink_menu.get(drink_code)
    
    order_item = {
        "code": drink_code,
        "name": item_info.get("name"),
        "price": item_info.get("price"),
        "quantity": quantity
    }
    
    current_order.append(order_item)
    logging.info(f"Added {quantity} of {drink_code} to order")

def calculate_total(order_list):
    total = 0
    for i in range(len(order_list)):
        price = order_list[i].get("price")
        quantity = order_list[i].get("quantity")
        total += price * quantity
    return total

def view_order():
    if len(current_order) == 0:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<5} | {'Tên đồ uống':<20} | {'Đơn giá':<10} | {'Số lượng':<10} | {'Thành tiền':<15}")
    print("-" * 70)
    
    for i in range(len(current_order)):
        code = current_order[i].get("code")
        name = current_order[i].get("name")
        price = current_order[i].get("price")
        quantity = current_order[i].get("quantity")
        subtotal = price * quantity
        print(f"{code:<5} | {name:<20} | {price:<10,.0f} | {quantity:<10} | {subtotal:<15,.0f} VNĐ")
        
    print("-" * 70)
    total_amount = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total_amount:,.0f} VNĐ")

def clear_order():
    current_order.clear()

def checkout():
    if len(current_order) == 0:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return
        
    print("\n--- THANH TOÁN ---")
    total_amount = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total_amount:,.0f} VNĐ")
    
    confirm = input(f"Xác nhận thanh toán {total_amount:,.0f} VNĐ? (y/n): ").strip().lower()
    
    match confirm:
        case "y":
            print("Thanh toán thành công.")
            logging.info("Checkout successful")
            clear_order()
            print("Giỏ hàng đã được làm trống.")
        case "n":
            print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
        case _:
            print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")