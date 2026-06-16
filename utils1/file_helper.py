import os


def create_folder():

    print(
        "----- KHỞI TẠO THƯ MỤC "
        "HỆ THỐNG -----"
    )

    folder_name = (
        "aviation_logs"
    )

    if not os.path.exists(
        folder_name
    ):

        print(
            f"[SYSTEM] Thư mục "
            f"'{folder_name}' "
            f"chưa tồn tại. "
            f"Đang tiến hành "
            f"khởi tạo..."
        )

        os.mkdir(folder_name)

        print(
            "[SYSTEM] Tạo thư mục "
            "thành công!"
        )

    else:

        print(
            "Thư mục đã tồn tại, "
            "bỏ qua bước khởi tạo"
        )