import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {code} | Tên: {name} | Giá: {price} | Rating: {rating}"

    for product in product_list:
        try:
            data = product.split("-")

            code = data[0]
            name = data[1]
            price = int(data[2])
            rating = data[3]

            info = {
                "code": f"{code:<10}",
                "name": f"{name:<20}",
                "price": f"{price:,} VND",
                "rating": f"{rating}*"
            }

            print(template.format_map(info))

        except IndexError:
            print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")

        except ValueError:
            print(f"Bỏ qua sản phẩm {data[0]} do dữ liệu không hợp lệ")


def sort_products():
    def sort_key(product):
        data = product.split("-")

        if len(data) < 4:
            return (999999, 999999)

        price = data[2]
        rating = data[3]

        if not price.isdigit():
            return (999999, 999999)

        return (-float(rating), int(price))

    product_list.sort(key=sort_key)

    print("--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(product_list, start=1):
        print(f"{index}. {product}")


def calculate_total_value():
    prices = []

    for product in product_list:
        try:
            data = product.split("-")
            price = data[2]

            if price.isdigit():
                prices.append(int(price))

        except IndexError:
            continue

    total = functools.reduce(lambda acc, value: acc + value, prices, 0)

    return total

def show_total_value():
    total = calculate_total_value()

    print("--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND")

while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        display_labels()

    elif choice == "2":
        sort_products()

    elif choice == "3":
        show_total_value()

    elif choice == "4":
        print("Hệ thống đã đóng.")
        break

    else:
        print("Lựa chọn không hợp lệ.")