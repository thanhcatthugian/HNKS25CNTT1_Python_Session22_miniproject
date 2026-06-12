import logging

logging.basicConfig(
    filename="devices_change.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
     datefmt="%Y-%m-%d %H:%M:%S"
)

devices_change = logging.getLogger(__name__)

devices = [

    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},

    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}

]

ERR_E01 = "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!"
ERR_E02 = "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!"
ERR_E03 = "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!"
ERR_E04 = "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!"
ERR_E05 = "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"


def show_devices(devices_list):
    devices_change.debug(f"Đang hiển thị danh sách cho {len(devices_list)} thiết bị")
    if len(devices) <=0:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return False
    else:
        print("--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---\n"
              "MÃ TB | VỊ TRÍ PHÂN XƯỞNG            | CHỈ SỐ CŨ | CHỈ SỐ MỚI | TRẠNG THÁI\n"
              "-----------------------------------------------------------------------\n"
              )
        for i in devices_list:
            print(f"{i["id"]:<5} | {i["location"]:<20}        | {i["old_index"]:<10} | {i["new_index"]:<10} | {i["status"]:<10}")
        print("-----------------------------------------------------------------------\n")
        devices_change.info("User viewed the device list")

def update_indices(devices_list):
    devices_change.debug(f"Đang cập nhật chỉ số điện cho {len(devices_list)} thiết bị")
    print("--- CẬP NHẬT CHỈ SỐ ĐIỆN ---")
    while True:
        found = False
        new_id = input("Nhập mã thiết bị: ").strip().upper()
        if new_id == "":
            print("Không để trống mã thiết bị")
        else:
            for i in devices_list:
                if i["id"] == new_id:
                    found = True
                    print(f"Chỉ số cũ: {i["new_index"]}")
                    while True:
                        try:
                            new_index = int(input("Nhập chỉ số mới: "))
                        except ValueError:
                            print(ERR_E03)
                            devices_change.error(f"User tried to enter wrong type of new_index")
                        else:
                            if new_index < i["new_index"]:
                                print(ERR_E02)
                                devices_change.error(f"User tried to enter new_index lower than the old one")
                            elif new_index < 0:
                                print(ERR_E03)
                                devices_change.error(f"User tried to put the number that lower than 0")
                            else:
                                i["old_index"] = i["new_index"]
                                i["new_index"] = new_index
                                print(f"[Thành công]: Thiét bị {new_id} đã được cập nhật số liệu mới")
                                devices_change.info(f"Successfully update new index for {new_id}")
                                break
            if not found:
                print(ERR_E01)
                devices_change.warning(f"Update information failed. Not found id {new_id} in the list")
            else:
                break

def trigger_overload_alert(devices_list):
    devices_change.debug(f"Đang kích hoạt trạng thái cảnh báo cho {len(devices_list)} thiết bị")
    print("--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ---")
    while True:
        found = False
        new_id = input("Nhập mã thiết bị: ").strip().upper()
        if new_id == "":
            print("Không để trống mã thiết bị")
        else:
            for i in devices_list:
                if i["id"] == new_id:
                    found = True
                    consumed_electricity = i["new_index"] - i["old_index"]
                    if i["status"] == "Normal" and consumed_electricity  >5000:
                        print(f"Tìm thấy thiết bị tại: {i["location"]} (Lượng tiêu thụ: {consumed_electricity} kWh)")
                        devices_change.warning(f"[Warning]: System {new_id} is already overwheelmed the safty consume rate, change status into OVERLOAD!")
                        i["status"] = "Overload"
                        print(f"[Thành công]: Thiết bị {new_id} đã được kích hoạt trạng thái OVERLOAD!")
                    elif i["status"] == "Normal" and consumed_electricity  <= 5000:
                        print("Lượng tiêu thụ đang ở trạng thái bình thường,giữ nguyên trạng thái hiện tại")
                        devices_change.info(f"Device {new_id} still in the safe range so it will keep its status")
                    elif i["status"] == "Overload":
                        print(ERR_E04)
                        devices_change.warning(f"User tried to update status overload for {new_id} which alredy been overload before")
            if not found:
                print(ERR_E01)
                devices_change.warning(f"Update information failed. Not found id {new_id} in the list")
            else:
                break

def calculate_energy_financials(devices_list):
    devices_change.debug(f"Đang tính toán số điện và tổng tiền phải trả cho {len(devices_list)} thiết bị")
    global amount_consumed
    amount_consumed = 0
    for i in devices_list:
        amount_consumed += i["new_index"] - i["old_index"]
        total_before_discount = 3000*amount_consumed
        if amount_consumed < 50000:
            discount = 0
            total_after_discount = total_before_discount
        elif amount_consumed >= 50000:
            discount = 3
            total_after_discount = total_before_discount*0.97
        return [amount_consumed,discount,total_after_discount]
if __name__ == "__main__":
    while True:
        try:
            decision = int(input("==============================================================\n"
                            "              SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN            \n"
                            "==============================================================\n"
                            "1. Xem danh sách thiết bị giám sát\n"
                            "2. Cập nhật chỉ số điện tiêu thụ (Check-in)\n"
                            "3. Kích hoạt trạng thái cảnh báo quá tải\n"
                            "4. Tính tổng lượng điện & Chi phí năng lượng\n"
                            "5. Thoát chương trình\n"
                            "==============================================================\n"
                            "Mời chọn chức năng (1-5): "
                            ))
        except ValueError:
            print(ERR_E05)
        else:
            match decision:
                case 1:
                    show_devices(devices)
                case 2:
                    update_indices(devices)
                case 3:
                    trigger_overload_alert(devices)
                case 4:
                    print("--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---\n"
                        f"+ Tổng lượng điện tiêu thụ thực tế: {calculate_energy_financials(devices)[0]:,} kWh\n"
                        f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {calculate_energy_financials(devices)[1]}%\n"
                        f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {calculate_energy_financials(devices)[2]:,} VND"
                        )
                    devices_change.info("User just displayed total amount of consumed electricity and total fee that they have to pay after discount from government")
                case 5:
                    print("Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor !\n"
                        "[Chương trình kết thúc]"
                        )
                    devices_change.info("User left the menu")
                    break
                case _:
                    print(ERR_E05)