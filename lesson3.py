import re

class MemberCard():
    point_value_vnd  = 1000
    
    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"
        
    @property # thông tin cần prv
    def points(self):
        return self.__points
    
    @property
    def tier(self):
        return self.__tier
    
    @staticmethod # không dùng self
    def validate_card_id(card_id):
        return bool(re.match(r"^RC\d{2}$", card_id))

    def calculate_point(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned
        update = False
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            update = True
        return earned, update
            
    def redeem_point(self, used_point):
        if used_point <= 0:
            return False, 0
        elif used_point > self.__points:
             return False, 0 
        else:
            self.__points -= used_point
            count = used_point * MemberCard.point_value_vnd 
            return True, count
        
    @classmethod # làm việc với attribute
    def update_point(cls, new_val):
        if new_val > 0:
            cls.point_value_vnd = new_val
            
card_data = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

card_data[0].calculate_point(1500000)
card_data[1].calculate_point(200000)


def find_card(card_id):
    for card in card_data:
        if card.card_id == card_id:
            return card
    return None

# hàm chức năng 
def show_cards():
    print("--- DANH SÁCH THẺ THÀNH VIÊN ---")
    if len(card_data) == 0:
        print("Chưa có thẻ thành viên nào.")
        return
    for i, card in enumerate(card_data):
        print(
            f"{i+1}. Mã: {card.card_id} | "
            f"Tên: {card.name} | "
            f"Điểm: {card.points} | "
            f"Hạng: {card.tier}"
        )

def register_card():
    print("--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
    card_id = input("Nhập mã thẻ: ").strip().upper()
    if not MemberCard.validate_card_id(card_id):
        print("Mã thẻ không hợp lệ!")
        return

    if find_card(card_id):
        print("Mã thẻ đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên khách hàng: ").strip()
    new_card = MemberCard(card_id, name)
    card_data.append(new_card)
    
    print("Đăng ký thẻ thành công!")
    print(f"Mã thẻ: {new_card.card_id}")
    print(f"Tên khách hàng: {new_card.name}")
    print(f"Điểm ban đầu: {new_card.points}")
    print(f"Hạng thẻ: {new_card.tier}")

def earn_points_menu():
    print("--- KHÁCH MUA HÀNG (TÍCH ĐIỂM) ---")
    card_id = input("Nhập mã thẻ: ").strip().upper()
    card = find_card(card_id)
    if card is None:
        print("Không tìm thấy thẻ!")
        return
    try:
        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
        if bill_amount <= 0:
            print("Hóa đơn phải lớn hơn 0!")
            return
    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return
    earned, update = card.calculate_point(bill_amount)

    print(f"\nKhách hàng: {card.name}")
    print(f"Hóa đơn: {bill_amount:,} VNĐ")
    print(f"Số điểm được tích: {earned}")
    print(f"Tổng điểm hiện tại: {card.points}")
    
    if update:
        print("Chúc mừng! Khách hàng đã được nâng hạng VIP.")

    print(f"Hạng thẻ hiện tại: {card.tier}")

def redeem_points_menu():
    print("--- KHÁCH DÙNG ĐIỂM (ĐỔI ƯU ĐÃI) ---")
    card_id = input("Nhập mã thẻ: ").strip().upper()
    card = find_card(card_id)
    if card is None:
        print("Không tìm thấy thẻ!")
        return
    try:
        used_point = int(input("Nhập số điểm muốn sử dụng: "))
    except ValueError:
        print("Điểm phải là số nguyên!")
        return

    success, discount = card.redeem_point(used_point)

    if success:
        print(f"Đã trừ {used_point} điểm.")
        print(f"Khách hàng được giảm giá {discount} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {card.points}")
        print(f"Hạng thẻ hiện tại: {card.tier}")
    else:
        print("Không thể đổi điểm!")
        print("Số điểm muốn sử dụng vượt quá số điểm hiện có hoặc không hợp lệ.")
        print(f"Điểm hiện tại của khách: {card.points}")
        print(f"Số điểm sau giao dịch: {card.points}")

def update_point_menu():
    print("--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
    print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd} VNĐ")
    try:
        new_val = int(input("Nhập tỷ giá mới cho 1 điểm: "))
        if new_val <= 0:
            print("Tỷ giá phải lớn hơn 0!")
            return
    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return
    MemberCard.update_point(new_val)
    print("Cập nhật tỷ giá thành công!")
    print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

def main():
    while True:
        print('''
===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====
1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)
6. Thoát chương trình
=================================================
            ''')
        choice = input("Chọn chức năng (1-6): ")
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ!")
            continue
        choice = int(choice)
        match choice:
            case 1:
                show_cards()

            case 2:
                register_card()

            case 3:
                earn_points_menu()

            case 4:
                redeem_points_menu()

            case 5:
                update_point_menu()

            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
                break
            
            case _:
                print("Lua chon khong hop le!")
                
if __name__ == "__main__":
    main()