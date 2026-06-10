import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def calculate_actual_pay(player_dict):
    """
    Tính lương thực nhận.
    """
    if player_dict["status"] == "Benched":
        return player_dict["salary"] * 0.5

    return player_dict["salary"]


def display_roster(roster_list):
    """
    Hiển thị đội hình.
    """
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(
        f"{'ID':<8} | {'Tên tuyển thủ':<20} | "
        f"{'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}"
    )
    print("-" * 80)

    for player in roster_list:
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"

        name = player["name"]

        if status == "Benched":
            name += " [DỰ BỊ]"

        print(
            f"{player['player_id']:<8} | "
            f"{name:<20} | "
            f"{player['role']:<15} | "
            f"{player['salary']:<12,.1f} | "
            f"{status}"
        )

    logging.info("Coach viewed the team roster.")


def sign_player(roster_list):
    """
    Chiêu mộ tuyển thủ mới.
    """
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    for player in roster_list:
        if player["player_id"] == player_id:
            print(
                f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại."
            )

            logging.warning(
                f"Failed to sign player - "
                f"Duplicate player ID {player_id}"
            )
            return

    name = input(
        "Nhập tên tuyển thủ: "
    ).title()

    role = input(
        "Nhập vị trí thi đấu: "
    ).title()

    while True:
        try:
            salary = float(
                input(
                    "Nhập mức lương hàng tháng: "
                )
            )

            if salary <= 0:
                print(
                    "Lương phải là số dương. "
                    "Vui lòng nhập lại."
                )
                continue

            break

        except ValueError:
            print(
                "Lương phải là số. "
                "Vui lòng nhập lại."
            )

            logging.warning(
                "Failed to sign player - "
                "Invalid salary input"
            )

    roster_list.append(
        {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": "Active"
        }
    )

    print(
        f"Thành công: Đã chiêu mộ tuyển thủ {name}."
    )

    logging.info(
        f"Signed new player {name} "
        f"with salary {salary}"
    )


def update_player_status(roster_list):
    """
    Cập nhật lương hoặc trạng thái.
    """
    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()

    for player in roster_list:

        if player["player_id"] == player_id:

            print(f"\nTuyển thủ: {player['name']}")
            print(f"Vị trí: {player['role']}")
            print(
                f"Lương hiện tại: "
                f"{player['salary']:,.1f}"
            )
            print(
                f"Trạng thái hiện tại: "
                f"{player['status']}"
            )

            print("\n1. Cập nhật lương")
            print("2. Cập nhật trạng thái")

            choice = input(
                "Chọn chức năng cập nhật (1-2): "
            )

            match choice:

                case "1":

                    while True:

                        try:
                            new_salary = float(
                                input(
                                    "Nhập mức lương mới: "
                                )
                            )

                            if new_salary <= 0:
                                print(
                                    "Lương phải lớn hơn 0."
                                )
                                continue

                            old_salary = player["salary"]
                            player["salary"] = new_salary

                            logging.info(
                                f"Updated player "
                                f"{player_id} salary "
                                f"from {old_salary} "
                                f"to {new_salary}"
                            )

                            print(
                                "Thành công: "
                                "Đã cập nhật lương."
                            )
                            return

                        except ValueError:
                            print(
                                "Lương phải là số."
                            )

                case "2":

                    print("\n1. Active")
                    print("2. Benched")

                    status_choice = input(
                        "Nhập lựa chọn trạng thái (1-2): "
                    )

                    if status_choice == "1":
                        player["status"] = "Active"
                    elif status_choice == "2":
                        player["status"] = "Benched"

                    logging.info(
                        f"Updated player "
                        f"{player_id} status to "
                        f"{player['status']}"
                    )

                    print(
                        "Thành công: "
                        "Đã cập nhật trạng thái."
                    )
                    return

    print(
        f"Không tìm thấy tuyển thủ "
        f"mang mã {player_id}."
    )

    logging.warning(
        f"Failed to update player - "
        f"Player ID {player_id} not found"
    )


def generate_payroll_report(roster_list):
    """
    Báo cáo quỹ lương.
    """
    if not roster_list:
        print(
            "Đội hình hiện đang trống. "
            "Tổng quỹ lương: 0.0"
        )
        return

    total_payroll = 0

    print(
        "\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---"
    )

    print(
        f"{'ID':<8} | {'Tên tuyển thủ':<15} | "
        f"{'Trạng thái':<10} | "
        f"{'Lương gốc':<12} | "
        f"{'Lương thực nhận'}"
    )

    print("-" * 80)

    for player in roster_list:

        try:
            actual_pay = calculate_actual_pay(
                player
            )

            print(
                f"{player['player_id']:<8} | "
                f"{player['name']:<15} | "
                f"{player['status']:<10} | "
                f"{player['salary']:<12,.1f} | "
                f"{actual_pay:,.1f}"
            )

            total_payroll += actual_pay

        except KeyError as error:
            print(
                "Lỗi: Một tuyển thủ "
                "đang bị thiếu dữ liệu."
            )

            logging.error(
                f"Missing key while generating "
                f"payroll report: {error}"
            )

    print("-" * 80)

    print(
        f"Tổng quỹ lương hàng tháng: "
        f"{total_payroll:,.1f}"
    )

    logging.info(
        f"Generated monthly payroll report. "
        f"Total: {total_payroll}"
    )


if __name__ == "__main__":

    while True:

        print(
            "\n===== HỆ THỐNG QUẢN LÝ "
            "ĐỘI HÌNH RIKKEI ESPORTS ====="
        )
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái")
        print("4. Báo cáo quỹ lương")
        print("5. Thoát hệ thống")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        match choice:

            case "1":
                display_roster(roster)

            case "2":
                sign_player(roster)

            case "3":
                update_player_status(roster)

            case "4":
                generate_payroll_report(roster)

            case "5":
                logging.info(
                    "Roster system shutdown."
                )
                print("Đã thoát hệ thống.")
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )