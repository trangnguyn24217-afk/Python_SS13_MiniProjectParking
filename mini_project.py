# ==============================
# SMART PARKING SYSTEM
# ==============================

parking_lot = []
next_id = 1


def show_menu():
    print("\n" + "=" * 50)
    print("        QUẢN LÝ BÃI XE - SMART PARKING")
    print("=" * 50)
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Xử lý xe ra & Tính phí)")
    print("5. Thoát chương trình")
    print("=" * 50)


def check_in():
    global next_id

    plate = input("Nhập biển số xe: ").strip()

    if plate == "":
        print("[ERR-01] Biển số không được để trống!")
        return

    # Kiểm tra trùng biển số
    for car in parking_lot:
        if car["plate"] == plate:
            print("[ERR-02] Biển số đã tồn tại trong hệ thống!")
            return

    while True:
        try:
            vehicle_type = int(
                input("Nhập loại xe (1-Xe máy, 2-Ô tô): ")
            )

            if vehicle_type not in [1, 2]:
                print("[ERR-03] Loại xe chỉ được nhập 1 hoặc 2!")
                continue
            break

        except ValueError:
            print("[ERR-03] Vui lòng nhập số 1 hoặc 2!")

    while True:
        try:
            entry_time = int(input("Nhập giờ vào: "))
            break
        except ValueError:
            print("[ERR-04] Giờ vào phải là số nguyên!")

    car = {
        "id": next_id,
        "plate": plate,
        "type": vehicle_type,
        "entry_time": entry_time
    }

    parking_lot.append(car)

    print(f"[Thành công] Đã thêm xe ID {next_id}")
    next_id += 1


def inventory_report():
    if len(parking_lot) == 0:
        print("[Thông báo]: Bãi xe hiện đang trống!")
        return

    print("\n")
    print(f"{'ID':<5}{'Biển số xe':<20}{'Loại xe':<15}{'Giờ vào'}")
    print("-" * 55)

    for car in parking_lot:
        vehicle_name = "Xe máy" if car["type"] == 1 else "Ô tô"

        print(
            f"{car['id']:<5}"
            f"{car['plate']:<20}"
            f"{vehicle_name:<15}"
            f"{car['entry_time']}"
        )


def search_vehicle():
    plate = input("Nhập biển số xe cần tìm: ").strip()

    if plate == "":
        print("[ERR-01] Biển số không được để trống!")
        return

    for car in parking_lot:
        if car["plate"] == plate:
            print("Thông tin chi tiết:")
            print(car)
            return

    print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")


def calculate_fee(vehicle_type, hours):
    if vehicle_type == 1:
        return hours * 5000
    else:
        return hours * 10000


def check_out():
    plate = input("Nhập biển số xe cần ra: ").strip()

    if plate == "":
        print("[ERR-01] Biển số không được để trống!")
        return

    found_car = None

    for car in parking_lot:
        if car["plate"] == plate:
            found_car = car
            break

    if found_car is None:
        print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
        return

    while True:
        try:
            exit_time = int(input("Nhập giờ ra: "))

            if exit_time < found_car["entry_time"]:
                print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                continue

            break

        except ValueError:
            print("[ERR-05] Giờ ra phải là số nguyên!")

    hours = exit_time - found_car["entry_time"]

    if hours == 0:
        hours = 1

    fee = calculate_fee(found_car["type"], hours)

    print(f"Tổng phí phải trả: {fee:,} VNĐ")

    parking_lot.remove(found_car)

    print(
        f"[Thành công]: Đã xóa xe ID {found_car['id']} thành công!"
    )


# ==============================
# CHƯƠNG TRÌNH CHÍNH
# ==============================

while True:
    show_menu()

    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5): "))

        if choice == 1:
            check_in()

        elif choice == 2:
            inventory_report()

        elif choice == 3:
            search_vehicle()

        elif choice == 4:
            check_out()

        elif choice == 5:
            print("Thoát chương trình...")
            break

        else:
            print("[ERR-99] Vui lòng chọn từ 1 đến 5!")

    except ValueError:
        print("[ERR-98] Vui lòng nhập số nguyên!")