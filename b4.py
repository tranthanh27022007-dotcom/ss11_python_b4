""" 
START

Khởi tạo product_list

WHILE True:
    In menu lựa chọn
    Nhập choice

    IF choice == '1':
        FOR mỗi product trong product_list:
            In thông tin sản phẩm
            IF product.quantity < 5:
                In cảnh báo sắp hết hàng

    ELSE IF choice == '2':
        Nhập product_id
        Nhập quantity
        Tìm sản phẩm theo ID
        IF tìm thấy:
            IF product.quantity >= quantity:
                product.quantity -= quantity
                product.sold += quantity
                In "Bán thành công"
            ELSE:
                In "Không đủ hàng"
        ELSE:
            In "Không tìm thấy sản phẩm"

    ELSE IF choice == '3':
        Nhập product_id
        Nhập quantity
        Tìm sản phẩm theo ID
        IF tìm thấy:
            product.quantity += quantity
            In "Nhập hàng thành công"
        ELSE:
            In "Không tìm thấy sản phẩm"

    ELSE IF choice == '4':
        total_revenue = 0
        FOR mỗi product:
            revenue = price * sold
            In thông tin doanh thu
            total_revenue += revenue
        In tổng doanh thu

    ELSE IF choice == '5':
        In "Thoát chương trình"
        BREAK

END

 """

product_list = [

    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quan kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Vay cong sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]
while True:
    print('1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho')
    print('2. Bán sản phẩm cho khách')
    print('3. Nhập thêm hàng vào kho')
    print('4. Xem báo cáo doanh thu')
    print('5. Thoát')
    choice = input('Nhập lựa chọn của bạn: ')
    if choice == '1':
        for product in product_list:
            print(f"ID: {product['product_id']}, Name: {product['product_name']}, Price: {product['price']}, Quantity: {product['quantity']}")
            if product['quantity'] < 5:
                print('Cảnh báo: Sản phẩm sắp hết hàng!')
    elif choice == '2':
        product_id = input('Nhập ID sản phẩm cần bán: ')
        quantity = int(input('Nhập số lượng cần bán: '))
        for product in product_list:
            if product['product_id'] == product_id:
                if product['quantity'] >= quantity:
                    product['quantity'] -= quantity
                    product['sold'] += quantity
                    print('Sản phẩm đã được bán thành công!')
                else:
                    print('Không đủ hàng trong kho để bán.')
                break
        else:
            print('Không tìm thấy sản phẩm với ID đã nhập.')
    elif choice == '3':
        product_id = input('Nhập ID sản phẩm cần nhập thêm: ')
        quantity = int(input('Nhập số lượng cần nhập thêm: '))
        for product in product_list:
            if product['product_id'] == product_id:
                product['quantity'] += quantity
                print('Sản phẩm đã được nhập thêm thành công!')
                break
        else:
            print('Không tìm thấy sản phẩm với ID đã nhập.')
    elif choice == '4':
        total_revenue = 0
        for product in product_list:
            revenue = product['price'] * product['sold']
            total_revenue += revenue
            print(f"ID: {product['product_id']}, Name: {product['product_name']}, Sold: {product['sold']}, Revenue: {revenue}")
        print(f'Tổng doanh thu: {total_revenue}')
    elif choice == '5':
        print('Thoát chương trình. Hẹn gặp lại!')
        break
    
