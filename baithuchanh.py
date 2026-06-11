inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory_list):
    if not inventory_list:
        print('Kho hàng hiện đang trống!')
        return
    print('--- DANH SÁCH HÀNG TỒN KHO ---')
    print(f"{'ID':<5} | {'Tên hàng hóa':<20} | {'Số lượng tồn':<15}")
    print('-'*45)
    for inven in inventory_list:
        print((f"{inven['id']:<5} | {inven['name']:<20} | {inven['quantity']:<15}"))
    print('-'*45)
    
def find_inventory(inventory_list, inventory_id):
    for inven in inventory_list:
        if inventory_id.strip().upper() == inven['id']:
            return inven
    return 

def input_quantity_number(message):
    while True:
        try:
            quantity = int(input(message))
            if quantity > 0:
                return quantity
            quantity = int(input('Số lượng phải lớn hơn 0! Nhập lại: '))
            if quantity > 0:
                return quantity
        except ValueError:  
            quantity = int(input('Số lượng không hợp lệ! Nhập lại: '))
            if quantity > 0:
                return quantity
            
def add_item(inventory_list):
    print('--- NHẬP HÀNG HÓA MỚI ---')
    input_id = input('Nhập mã hàng hóa: ').strip().upper() 
    if not input_id:
        while True:
            input_id = input('Mã hàng hóa không được để trống! Nhập lại: ').strip().upper() 
            if input_id:
                break
    inven = find_inventory(inventory_list, input_id)
    if inven is not None:
        print(f'Mã hàng hóa có id {input_id} đã tồn tại')
        return
    input_name = input('Nhập tên hàng hóa: ')
    if not input_name:
        print('Tên hàng không để trống')
        return
    input_quantity = input_quantity_number('Nhập số lượng tồn kho: ')
    inventory_list.append({
        'id': input_id,
        'name': input_name,
        'quantity': input_quantity
    })
    print('Thêm hàng hóa vào kho thành công')
    
def update_quantity(inventory_list):
    input_id = input('Nhập mã hàng hóa cần sửa: ').strip().upper() 
    if not input_id:
        while True:
            input_id = input('Mã hàng hóa không được để trống! Nhập lại: ').strip().upper() 
            if input_id:
                break
    inven = find_inventory(inventory_list, input_id)
    if inven is None:
        print(f'Không tìm thấy hàng hóa có mã {input_id}')
        return
    input_quantity = input_quantity_number('Nhập số lượng tồn kho: ')
    inven['quantity'] = input_quantity
    print('Cập nhật số lượng thành công')

def main():
    while True:
        print("""
======================================
   QUẢN LÝ KHO HÀNG - GROCERY STORE
======================================
1. Xem danh sách hàng tồn kho
2. Nhập thêm hàng hóa mới
3. Cập nhật số lượng tồn kho theo ID
4. Thoát chương trình
======================================""")
        choice = input('Mời bạn chọn chức năng (1-4): ')
        match choice:
            case '1':
                show_inventory(inventory)
            case '2':
                add_item(inventory)
            case '3':
                update_quantity(inventory)
            case '4':
                print('Cảm ơn bạn đã sử dụng phần mềm!')
                print('[Chương trình kết thúc]')
                break
            case _:
                print('Lựa chọn không hợp lệ!')
                
if __name__ == '__main__':
    main()