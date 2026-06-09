blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def display_menu():
    """Hiển thị menu chính."""
    print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
    print("1. Xem danh sách túi máu trong kho")
    print("2. Nhập túi máu mới")
    print("3. Gia hạn / Sửa ngày hết hạn")
    print("4. Xuất / Hủy túi máu")
    print("5. Thoát chương trình")
    print("========================================")


def split_blood_bag(blood_bag):
    """Tách chuỗi túi máu thành list."""
    return blood_bag.split("-")


def find_blood_bag_index(inventory, bag_id):
    """Tìm vị trí túi máu theo mã. Không tìm thấy trả về -1."""
    bag_id = bag_id.strip().upper()

    for i in range(len(inventory)):
        if inventory[i].startswith(bag_id + "-"):
            return i

    return -1


def display_inventory(inventory):
    """Hiển thị danh sách túi máu và tổng thể tích."""
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print("\n--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("--------------------------------------------------------------")

    for blood_bag in inventory:
        parts = split_blood_bag(blood_bag)

        bag_id = parts[0]
        donor_name = parts[1]
        blood_type = parts[2]
        volume = int(parts[3])
        expiry_date = parts[4]

        total_volume += volume

        print(
            f"{bag_id:<6} | "
            f"{donor_name:<16} | "
            f"{blood_type:<8} | "
            f"{volume} ml   | "
            f"{expiry_date}"
        )

    print("--------------------------------------------------------------")
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    """Nhập túi máu mới vào kho."""
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ").strip().upper()

    if len(bag_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    if find_blood_bag_index(inventory, bag_id) != -1:
        print(f"Lỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor_name = input("Nhập tên người hiến: ").strip().title()

    if len(donor_name) == 0:
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    if len(blood_type) == 0:
        print("Lỗi: Nhóm máu không được để trống!")
        return

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    if len(expiry_date) == 0:
        print("Lỗi: Ngày hết hạn không được để trống!")
        return

    new_blood_bag = "-".join([bag_id, donor_name, blood_type, volume, expiry_date])
    inventory.append(new_blood_bag)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")


def update_expiry(inventory):
    """Gia hạn hoặc sửa ngày hết hạn của túi máu."""
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if len(bag_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry_date = input("Nhập ngày hết hạn mới: ").strip()

    if len(new_expiry_date) == 0:
        print("Lỗi: Ngày hết hạn không được để trống!")
        return

    parts = split_blood_bag(inventory[index])
    parts[4] = new_expiry_date

    inventory[index] = "-".join(parts)

    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")


def remove_blood_bag(inventory):
    """Xuất hoặc hủy túi máu khỏi kho."""
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if len(bag_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    inventory.pop(index)

    print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")


def main():
    """Hàm chính điều khiển chương trình."""
    while True:
        display_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_inventory(blood_inventory)

        elif choice == "2":
            add_blood_bag(blood_inventory)

        elif choice == "3":
            update_expiry(blood_inventory)

        elif choice == "4":
            remove_blood_bag(blood_inventory)

        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()