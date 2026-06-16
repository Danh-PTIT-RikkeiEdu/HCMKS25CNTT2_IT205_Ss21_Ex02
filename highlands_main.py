import logging
from pos_logic import (
    drink_menu, add_to_order, view_order, checkout,
    ItemNotFoundError, InvalidQuantityError
)

def handle_add_to_order():
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    drink_code = input("Nhập mã đồ uống: ").strip().upper()
    
    try:
        raw_qty = input("Nhập số lượng: ").strip()
        quantity = int(raw_qty)
        
        add_to_order(drink_code, quantity)
        
        item_name = drink_menu.get(drink_code).get("name")
        print(f"Đã thêm {quantity} x {item_name} vào giỏ hàng.")
        
    except ValueError:
        print("Vui lòng nhập số lượng là một số nguyên!")
        logging.error("ValueError - Invalid quantity input")
        
    except ItemNotFoundError as e:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        logging.warning(f"ItemNotFoundError - Code: {e}")
        
    except InvalidQuantityError as e:
        print("Số lượng phải lớn hơn 0!")
        logging.warning(f"InvalidQuantityError - Quantity: {e}")

def main():
    while True:
        choice = input("""
========== HIGHLANDS MINI POS ==========
1. Xem thực đơn
2. Thêm món vào giỏ
3. Xem giỏ hàng & Tính tổng tiền
4. Thanh toán & Xóa giỏ hàng
5. Thoát ca làm việc
========================================
Chọn chức năng (1-5): """).strip()

        match choice:
            case "1":
                print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
                for code, info in drink_menu.items():
                    name = info.get("name")
                    price = info.get("price")
                    print(f"[{code}] - {name} - {price:,.0f} VNĐ")
                    
            case "2":
                handle_add_to_order()
                    
            case "3":
                view_order()
                    
            case "4":
                checkout()
                    
            case "5":
                logging.info("Cashier logged out. System shutdown.")
                print("Đã thoát ca làm việc. Hẹn gặp lại!")
                break
                
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()