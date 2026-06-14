# main.py

import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]


def find_ticket_by_id(tickets: list, ticket_id: str) -> int:
    """
    Tìm vị trí của vé theo mã vé.

    Args:
        tickets: Danh sách vé.
        ticket_id: Mã vé cần tìm.

    Returns:
        int: Index của vé nếu tìm thấy, ngược lại trả về -1.
    """
    for index, ticket in enumerate(tickets):
        if ticket.get("ticket_id") == ticket_id:
            return index

    return -1


def display_tickets(tickets: list) -> None:
    """
    Hiển thị danh sách vé.
    """
    print("\n--- DANH SÁCH VÉ ---")

    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("Mã Vé | Tên Khách Hàng | Giá Vé | Chỗ Ngồi | Trạng Thái")
    print("-" * 70)

    for ticket in tickets:
        try:
            seat = ticket["seat"]
            status = ticket["status"]

            if status == "Cancelled":
                status += " [ĐÃ HỦY]"

            print(
                f"{ticket['ticket_id']:<6} | "
                f"{ticket['buyer_name']:<20} | "
                f"{ticket['price']:<7} | "
                f"{seat[0]}-{seat[1]:<5} | "
                f"{status}"
            )

        except KeyError as error:
            print(
                "Lỗi: Một vé đang bị thiếu dữ liệu, "
                "vui lòng kiểm tra lại."
            )
            logging.error(
                f"Missing key while displaying ticket: {error}"
            )

    print("-" * 70)

    logging.info("User viewed ticket list.")


def book_ticket(tickets: list) -> None:
    """
    Đặt vé mới.
    """
    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ").strip()

    if find_ticket_by_id(tickets, ticket_id) != -1:
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(
            f"Duplicate ticket ID entered: {ticket_id}"
        )
        return

    buyer_name = input("Nhập tên khách hàng: ").strip()

    while True:
        try:
            price = float(input("Nhập giá vé: "))

            if price <= 0:
                print(
                    "Giá vé phải lớn hơn 0. "
                    "Vui lòng nhập lại."
                )
                continue

            break

        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning(
                "Invalid price input while booking ticket"
            )

    seat_row = input(
        "Nhập khu vực ghế: "
    ).strip().upper()

    while True:
        try:
            seat_number = int(
                input("Nhập số ghế: ")
            )

            if seat_number <= 0:
                print(
                    "Số ghế phải lớn hơn 0. "
                    "Vui lòng nhập lại."
                )
                continue

            break

        except ValueError:
            print(
                "Số ghế phải là số nguyên. "
                "Vui lòng nhập lại."
            )

    ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_row, seat_number)
    }

    tickets.append(ticket)

    print(
        f"Thành công: Đã đặt vé {ticket_id} "
        f"cho khách hàng {buyer_name}."
    )

    logging.info(
        f"Booked new ticket {ticket_id} for {buyer_name}"
    )


def change_seat(tickets: list) -> None:
    """
    Đổi chỗ ngồi.
    """
    print("\n--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input(
        "Nhập mã vé cần đổi chỗ: "
    ).strip()

    index = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if index == -1:
        print(
            f"Không tìm thấy vé mang mã {ticket_id}."
        )

        logging.warning(
            f"Change seat failed - Ticket "
            f"{ticket_id} not found"
        )
        return

    new_row = input(
        "Nhập khu vực ghế mới: "
    ).strip().upper()

    while True:
        try:
            new_seat = int(
                input("Nhập số ghế mới: ")
            )

            if new_seat <= 0:
                print(
                    "Số ghế phải lớn hơn 0. "
                    "Vui lòng nhập lại."
                )
                continue

            break

        except ValueError:
            print(
                "Số ghế phải là số nguyên. "
                "Vui lòng nhập lại."
            )

    tickets[index]["seat"] = (
        new_row,
        new_seat
    )

    print(
        f"Thành công: Đã đổi chỗ vé "
        f"{ticket_id} sang {new_row}-{new_seat}."
    )

    logging.info(
        f"Seat changed for ticket "
        f"{ticket_id} to {new_row}-{new_seat}"
    )


def cancel_ticket(tickets: list) -> None:
    """
    Hủy vé.
    """
    print("\n--- HỦY VÉ ---")

    ticket_id = input(
        "Nhập mã vé cần hủy: "
    ).strip()

    index = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if index == -1:
        print(
            f"Không tìm thấy vé mang mã {ticket_id}."
        )

        logging.warning(
            f"Cancel ticket failed - "
            f"Ticket {ticket_id} not found"
        )
        return

    if tickets[index]["status"] == "Cancelled":
        print(
            f"Vé {ticket_id} đã ở trạng thái "
            "Cancelled trước đó."
        )
        return

    tickets[index]["status"] = "Cancelled"

    print(
        f"Thành công: Vé {ticket_id} đã được hủy."
    )

    logging.warning(
        f"Ticket {ticket_id} has been cancelled."
    )


def calculate_total_revenue(ticket_list: list) -> float:
    """
    Tính tổng doanh thu của các vé Booked.
    """
    total = 0.0

    for ticket in ticket_list:
        if ticket["status"] == "Booked":
            total += ticket["price"]

    return total


def calculate_revenue(tickets: list) -> None:
    """
    Báo cáo doanh thu.
    """
    print("\n--- BÁO CÁO DOANH THU ---")

    try:
        booked_count = 0
        cancelled_count = 0

        for ticket in tickets:
            if ticket["status"] == "Booked":
                booked_count += 1
            else:
                cancelled_count += 1

        revenue = calculate_total_revenue(
            tickets
        )

        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {revenue}")

        logging.info(
            f"Revenue report generated. Total: {revenue}"
        )

    except KeyError as error:
        print(
            "Lỗi: Một vé đang bị thiếu dữ liệu doanh thu."
        )
        print("Tổng doanh thu hợp lệ: 0.0")

        logging.error(
            f"Missing key while calculating revenue: {error}"
        )


def show_menu() -> None:
    """
    Hiển thị menu.
    """
    print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
    print("1. Xem danh sách vé đã bán")
    print("2. Đặt vé mới")
    print("3. Đổi chỗ ngồi")
    print("4. Hủy vé")
    print("5. Báo cáo doanh thu")
    print("6. Thoát chương trình")
    print("========================================")


def main() -> None:
    """
    Hàm điều hướng chương trình.
    """
    while True:
        show_menu()

        choice = input(
            "Chọn chức năng (1-6): "
        ).strip()

        try:
            choice = int(choice)

        except ValueError:
            print(
                "Lựa chọn phải là số từ 1 đến 6."
            )
            continue

        match choice:
            case 1:
                display_tickets(ticket_db)

            case 2:
                book_ticket(ticket_db)

            case 3:
                change_seat(ticket_db)

            case 4:
                cancel_ticket(ticket_db)

            case 5:
                calculate_revenue(ticket_db)

            case 6:
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống "
                    "quản lý vé Rikkei Esports."
                )

                logging.info(
                    "Ticket management system closed."
                )
                break

            case _:
                print(
                    "Vui lòng chọn từ 1 đến 6."
                )


if __name__ == "__main__":
    main()