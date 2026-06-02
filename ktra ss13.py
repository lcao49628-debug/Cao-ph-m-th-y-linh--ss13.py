employees = []
next_id = 101

while True:
    print("\n===== QUẢN LÝ NHÂN SỰ =====")
    print("1. Thêm nhân viên mới")
    print("2. Hiển thị danh sách")
    print("3. Tìm kiếm theo ID")
    print("4. Xóa nhân viên")
    print("0. Thoát")

    choice = input("Chọn chức năng: ")
    match choice:
        case "1":
            while True:
                name = input("Nhập tên nhân viên: ").strip()
                if name != "":
                    break
                print("Tên nhân viên không được để trống!")

            while True:
                try:
                    salary = float(input("Nhập lương: "))
                    if salary > 0:
                        break
                    print("Lương phải lớn hơn 0!")
                except:
                    print("Vui lòng nhập số hợp lệ!")
            employee = {
                "id": next_id,
                "name": name,
                "salary": salary
            }

            employees.append(employee)

            print(f"Thêm nhân viên thành công! ID: {next_id}")
            next_id += 1
        

        case 2:
            if len(employees) == 0:
                print("Chưa có dữ liệu nhân sự!")
            else:
                print(("ID"-"Tên" -"Lương"))

                for emp in employees:
                    print(
                        emp["id"],
                        emp["name"],
                        emp["salary"]
                    )
        case 3 :
            try:
                search_id = int(input("Nhập ID cần tìm: "))
                found = False

                for emp in employees:
                    if emp["id"] == search_id:
                        print(emp)
                        found = True
                        break

                if not found:
                    print(f"Không tìm thấy nhân viên có ID {search_id}!")

            except:
                print("ID không hợp l!")
        case 0:
            print("Thoát chương trình!")
            break
        case _:
            print("Vui lòng nhập lại!")
               