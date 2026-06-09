don_hang = [
    {'id':'OD001', 'name':'Tran Minh Cuong', 'price': 1500000, 'km': 25, 'price_go': 40000, 'total_price': 1540000, 'type': 'Đường dài'}
]

def show_order(orders):

    print(f"{'Mã':<6}|{'Tên người nhận':<25}|{'Giá hàng(VNĐ)':<15}|{'Khoảng cách(km)':<17}|{'Phí vận chuyển(VNĐ)':<20}|{'Tổng tiền thu(COD)':<20}|{'Tuyến vận tải'}")
    print('-'*140)

    for item in orders:
        print(f"{item['id']:<6}|{item['name']:<25}|{item['price']:<12}VNĐ|{item['km']:<15}KM|{item['price_go']:<17}VNĐ|{item['total_price']:<17}COD|{item['type']}")
    
    print('-'*140)

# nnn = (1, '2')
# print(nnn[1])

def type_order(km):

    if km >= 50:
        return (80000, 'Hỏa tốc liên tỉnh')
    elif km >= 15:
        return (40000, 'Đường dài')
    elif km >= 5:
        return (25000, 'Nội vùng')
    else:
        return (15000, 'Nội thành')


def add_order(orders):
    while True:
        input_id = input('Nhập mã sản phẩm: ').strip().upper()
        exit = False
        for item in orders:
            if input_id == item['id']:
                exit = True
                break
        
        if not exit:
            break
        else: 
            print('ID đã tồn tại')

    input_name = input('Nhập tên người nhận: ').strip()
    input_price = input('Nhập giá sản phẩm: ')
    input_km = int(input('Nhập khảng cách giao hàng: '))

    price_go = type_order(input_km)[0]

    total_pri = float(input_price) + float(price_go)

    new_order = {
        'id': input_id,
        'name': input_name,
        'price': input_price,
        'km': input_km,
        'price_go': price_go,
        'total_price': total_pri,
        'type': type_order(input_km)[1]
    }

    orders.append(new_order)

def update_order(orders):
    while True:
        check_id = input('Nhập mã sản phẩm: ').strip().upper()
        order = None

        for item in orders:
            if check_id == item['id']:
                order = item

        if order:
            break
        else:
            print('Không tìm thấy id')

    input_name = input('Nhập tên người nhận: ').strip()
    input_price = input('Nhập giá sản phẩm: ')
    input_km = int(input('Nhập khảng cách giao hàng: '))

    price_go = type_order(input_km)[0]

    total_pri = float(input_price) + float(price_go)

    order['name'] = input_name
    order['price'] = input_price
    order['km'] = input_km
    order['price_go'] = price_go
    order['total_price'] = total_pri
    order['type'] = type_order(input_km)[1]

def delete_order(orders):
    while True:
        check_id = input('Nhập mã sản phẩm: ').strip().upper()
        order = None

        for item in orders:
            if check_id == item['id']:
                order = item

        if order:
            break
        else:
            print('Không tìm thấy id')

   
    while True:
        dong_y = input('Bạn chắc chắn muốn xóa đơn hàng(Y/N): ')
        if dong_y == 'y' or dong_y == 'Y':
            orders.remove(order)
            print('Xóa thành công')
            break
        else:
            print('Hủy xóa thành công')
            break

def find_order(orders):
    while True:
        check_id = input('Nhập mã sản phẩm: ').strip().upper()
        order = None

        for item in orders:
            if check_id == item['id']:
                order = item

        if order:
            break
        else:
            print('Không tìm thấy id')

    find_order = [order]
    show_order(find_order)

def find_order_by_name(orders):
    find_order = []
    
    check_name = input('Nhập tên sản phẩm: ').strip()

    for item in orders:
        if check_name.lower() in item['name'].lower():
            find_order.append(item)
    
    if find_order == []:
        print('Không tìm thấy đơn hàng')
    else:    
        show_order(find_order)

def choice_type_find():
    choice = 0
    while choice != 3:
        choice = input('''
1. Tìm theo id
2. Tìm theo ten
3. Thoát                                              
Mời nhập lựa chọn: ''')
        if not choice.isdigit():
            print('Nhập số nguyên')
        else:
            choice = int(choice)
            match choice:
                case 1:
                    find_order(don_hang)
                case 2:
                    find_order_by_name(don_hang)
                case 3:
                    print('Thoát')
                case _:
                    print('Nhập sô 1-3')
            

def type_order_go(orders):
    htlt = 0
    dd = 0
    nv = 0
    nt = 0

    for item in orders:
        if item['type'] == 'Hỏa tốc liên tỉnh':
            htlt += 1
        elif item['type'] == 'Đường dài':
            dd += 1
        elif item['type'] == 'Nội vùng':
            nv += 1
        else:
            nt += 1

    print(f'''
Hỏa tốc liên tỉnh: {htlt}
Đường dài        : {dd}
Nội vùng         : {nv}
Nội thành        : {nt}                      
''')


def main():
    choice = 0

    while choice != 7:
        choice = input('''
1. Hiển thị danh sách đơn hàng
2. Tiếp nhận đơn hàng
3. Cập nhật thông tin đơn hàng
4. Hủy đơn hàng
5. Tìm kiếm đơn hàng
6. Thống kê phân loại tuyến giao
7. Thoát
                       
Mời chọn chức năng: _''')
        
        if not choice.isdigit():
            print('Nhập số nguyên!!')
        else:
            choice = int(choice)
            match choice:
                case 1:
                    show_order(don_hang)

                case 2:
                    add_order(don_hang)

                case 3:
                    update_order(don_hang)

                case 4:
                    delete_order(don_hang)

                case 5:
                    choice_type_find()

                case 6:
                    type_order_go(don_hang)

                case 7:
                    print('Thoát chương trình')

                case _:
                    print('Nhập từ 1-7')

main()