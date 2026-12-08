from quay_thuoc import make_shelf, receive, sell


def show_menu():
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    for i, drug in enumerate(shelf.items(), start=1):
        print(f"{i}. {drug[0]} | {drug[1]} | {drug[2]} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def do_receive(shelf):
    code = input("Mã thuốc: ")
    name = input("Tên thuốc: ")
    qty_text = input("Số hộp: ")
    kind, drug = receive(shelf, code, name, qty_text)
    if kind == "cộng":
        print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")
    else:
        print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")


def do_search(shelf):
    code = input("Mã thuốc: ")
    shelf.checks = 0
    index = shelf.find(code)
    if index is None:
        print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
    else:
        drug = shelf.get(index)
        print(f"Vị trí {index + 1}: {drug[1]}, còn {drug[2]} hộp (so sánh {shelf.checks} mã).")


def do_sell(shelf):
    code = input("Mã thuốc: ")
    qty_text = input("Số hộp: ")
    drug = sell(shelf, code, qty_text)
    print(f"Đã bán {qty_text.strip()} hộp {drug[0]}: còn {drug[2]} hộp.")


def main():
    shelf = make_shelf()
    actions = {"1": show_shelf, "2": do_receive, "3": do_search, "4": do_sell}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "5":
                print("Đã đóng quầy. Chúc sức khỏe!")
                break
            if choice not in actions:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
                continue
            actions[choice](shelf)
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            print("Đã đóng quầy. Chúc sức khỏe!")
            break


if __name__ == "__main__":
    main()