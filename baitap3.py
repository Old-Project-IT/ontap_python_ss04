products = []

def add_product():
    product_id = input("Nhập mã sản phẩm: ").strip().upper()
    name = input("Nhập tên sản phẩm: ").strip().title()

    try:
        price = float(input("Nhập giá sản phẩm: "))
        stock = int(input("Nhập số lượng tồn kho: "))

        if price < 0:
            raise ValueError("Giá không được âm!")

        if stock < 0:
            raise ValueError("Số lượng tồn kho không được âm!")

        products.append({
            "id": product_id,
            "name": name,
            "price": price,
            "stock": stock
        })

        print("Thêm sản phẩm thành công!")

    except ValueError as e:
        print(e)


def display_products():
    if not products:
        print("Kho hàng rỗng!")
        return
    print("===== DANH SÁCH SẢN PHẨM =====")
    for product in products:
        print(
            f"{product.get('id')} - {product.get('name')} - {product.get('price')} - {product.get('stock')}")

def find_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None


def search_product():
    product_id = input("Nhập mã sản phẩm: ").strip().upper()
    
    product = find_product(product_id)
    if product:
        print(product)
    else:
        print("Không tìm thấy sản phẩm!")


def import_stock():
    product_id = input("Nhập mã sản phẩm: ").strip().upper()

    product = find_product(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm!")
        return

    try:
        quantity = int(input("Nhập số lượng nhập thêm: "))

        if quantity < 0:
            raise ValueError("Số lượng không hợp lệ!")

        product["stock"] += quantity
        print("Nhập hàng thành công!")

    except ValueError as e:
        print(e)


def export_stock():
    product_id = input("Nhập mã sản phẩm: ").strip().upper()

    product = find_product(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm!")
        return

    try:
        quantity = int(input("Nhập số lượng xuất: "))

        if quantity < 0:
            raise ValueError("Số lượng không hợp lệ!")

        if quantity > product["stock"]:
            raise Exception("Xuất quá số lượng tồn kho!")

        product["stock"] -= quantity
        print("Xuất hàng thành công!")

    except ValueError as e:
        print(e)

    except Exception as e:
        print(e)


def calculate_inventory_value():
    if not products:
        print("Kho hàng rỗng!")
        return

    total = 0

    for product in products:
        total += product["price"] * product["stock"]

    print(f"Tổng giá trị kho: {total:,.0f} VNĐ")


def sort_products():
    products.sort(key=lambda x: x["price"])
    print("Sắp xếp theo giá thành công!")


def show_menu():
    print("""
===== INVENTORY MANAGEMENT =====
1. Thêm sản phẩm
2. Nhập hàng
3. Xuất hàng
4. Tìm sản phẩm
5. Xem tồn kho
6. Tính tổng giá trị kho
7. Sắp xếp theo giá
0. Thoát
""")


def main():
    while True:
        show_menu()

        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case "1":
                add_product()
            case "2":
                import_stock()
            case "3":
                export_stock()
            case "4":
                search_product()
            case "5":
                display_products()
            case "6":
                calculate_inventory_value()
            case "7":
                sort_products()
            case "0":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


main()