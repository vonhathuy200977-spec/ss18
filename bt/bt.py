def menu():
    print("="*40)
    print("QUẢN LÝ KHO HÀNG - GROCERY STORE")
    print("="*40)
    print("""
        1. Xem danh sách hàng tồn kho
        2. Nhập thêm hàng hóa mới
        3. Cập nhật số lượng tồn kho theo ID
        4. Thoát chương trình
    """)

def validate_input(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Dữ liệu không được để trống, nhập lại!")
            continue
        if input_type == "int":
            try:
                value = int(user_input)
                if value <= 0:
                    print("Dữ liệu phải là số nguyên dương!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ, nhập lại!")
                continue
        return user_input

def show_stock(inventory):
    if not inventory:
        print("kho hàng hiện đang trống")
        return
    print("-----DANH SÁCH HÀNG TỒN KHO-----")
    print(f"{"ID"} | {"Tên hàng hóa"} | {"Số lượng tồn kho"}")
    for value in inventory:
        print(f"{value.get('id')} | {value.get('name'):<12} | {value.get('quantity')}")

def add_item(inventory):
    while True:
        id_stock = validate_input("Nhập mã hàng hóa(ID): ")
        for value in inventory:
            if id_stock.lower() == value.get('id').lower():
                print("Mã hàng hóa tồn tại, vui lòng nhập lại")
                break
        else:
            name_stock = validate_input("Nhập tên hàng hóa: ")
            quantity_stock = validate_input("Nhập số lượng tồn kho: ","int")
            new_item = {
                "id": id_stock.strip(),
                "name": name_stock.strip(),
                "quantity": quantity_stock
            }

            inventory.append(new_item)
            print("Thêm hàng hóa thành công!")
            break

def update_quantity(inventory):
    id_stock = validate_input("Nhập ID hàng hóa cần cập nhật: ")
    for item in inventory:
        if item["id"].lower() == id_stock.lower():
            new_quantity = validate_input(
                "Nhập số lượng mới: ",
                "int"
            )
            item["quantity"] = new_quantity
            print("Cập nhật số lượng thành công!")
            return

    print(f"Không tìm thấy hàng hóa có mã {id_stock}!")

def main():
    inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]
    while True:
        menu()
        choice = input("hãy nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                show_stock(inventory)
            case "2":
                add_item(inventory)
            case "3":
                update_quantity(inventory)
            case "4":
                print("thoát chương trình thành công")
                break
            case _:
                print("lựa chọn ko hợp lệ")

main()