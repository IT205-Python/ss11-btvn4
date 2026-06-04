product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7}
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            for index, product in enumerate(product_list, start=1):
                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ")
        product_id = product_id.strip().upper()

        found_product = None

        for product in product_list:
            if product["product_id"] == product_id:
                found_product = product
                break

        if found_product is None:
            print("Không tìm thấy sản phẩm cần bán")
        else:
            quantity_input = input("Nhập số lượng khách mua: ")

            if quantity_input.isdigit() == False:
                print("Số lượng mua không hợp lệ")
            else:
                buy_quantity = int(quantity_input)

                if buy_quantity <= 0:
                    print("Số lượng mua không hợp lệ")
                elif buy_quantity > found_product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                else:
                    found_product["quantity"] -= buy_quantity
                    found_product["sold"] += buy_quantity

                    total_money = buy_quantity * found_product["price"]

                    print("Bán hàng thành công")
                    print(f"Khách cần thanh toán: {total_money}")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ")
        product_id = product_id.strip().upper()

        found_product = None

        for product in product_list:
            if product["product_id"] == product_id:
                found_product = product
                break

        if found_product is None:
            print("Không tìm thấy sản phẩm cần nhập kho")
        else:
            quantity_input = input("Nhập số lượng nhập thêm: ")

            if quantity_input.isdigit() == False:
                print("Số lượng nhập kho không hợp lệ")
            else:
                import_quantity = int(quantity_input)

                if import_quantity <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                else:
                    found_product["quantity"] += import_quantity

                    print("Nhập kho thành công")
                    print(f"Tồn kho mới: {found_product['quantity']}")

    elif choice == "4":
        total_revenue = 0
        best_seller = None
        max_sold = 0
        has_revenue = False

        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

        for index, product in enumerate(product_list, start=1):
            revenue = product["price"] * product["sold"]
            total_revenue += revenue

            print(
                f"{index}. {product['product_name']} | "
                f"Đã bán: {product['sold']} | "
                f"Doanh thu: {revenue}"
            )

            if product["sold"] > 0:
                has_revenue = True

            if product["sold"] > max_sold:
                max_sold = product["sold"]
                best_seller = product["product_name"]

        if has_revenue == False:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller}")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")