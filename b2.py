saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]
print('''
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
''')
while True :
    choice = input("mời bạn chọn 1-7")
    match choice :
        case "1" :
            if len(saving_accounts) == 0 :
                print("chưa có dữ liệu")
            else :
                print("Danh sách sổ tiết kiệm:")
                for i,v in enumerate(saving_accounts,start=1) :
                    print(f"{i}, | Mã số : {v['account_id']} | tên khách hàng {v['customer_name']} | số tiền gửi {v['balance']} | kỳ hạn {v['term_months']} | lãi xuất {v['interest_rate']} %/năm | trạng thái {v['status']}") 
        case "2" :
            found = False
            ma_so = input('Nhập mã sổ tiết kiệm:').strip().upper()
            for i in saving_accounts :
                if i['account_id'] == ma_so :
                    print("Mã sổ tiết kiệm không được trùng")
                    found = True
            if not found :
                name = input("nhập tên khách hàng").strip()
                price = int(input('Nhập số tiền gửi:'))
                kyhan = int(input('Nhập kỳ hạn gửi theo tháng:'))
                laixuat = float(input('Nhập lãi suất năm:'))
                status = 'active' 
                if price <= 0 or kyhan <= 0 or laixuat <= 0 :
                    print("lỗi không dược nhỏ hơn không")
                    continue
                else :
                    new_saving = {
                        'account_id' : ma_so ,
                        'customer_name' : name ,
                        'balance' : price ,
                        'term_months' :kyhan ,
                        'interest_rate' :laixuat,
                        'status' :status 
                    }
                    saving_accounts.append(new_saving)
                    print("thêm sổ thành công")
        case "3" :
                found = False
                msp = input("- Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

                for i in saving_accounts :
                    if i['account_id'] == msp :
                        found = True

                        if i['status'] == 'active' :

                            new_name = input("- Nhập tên khách hàng mới: ").strip()

                            if new_name == "" :
                                print("Tên khách hàng không được để trống")

                            else :
                                new_balance = int(input("- Nhập số tiền gửi mới: "))
                                new_term = int(input("- Nhập kỳ hạn mới theo tháng: "))
                                new_rate = float(input("- Nhập lãi suất năm mới: "))

                                if new_balance <= 0 or new_term <= 0 or new_rate <= 0 :
                                    print("Dữ liệu không hợp lệ")

                                else :
                                    i['customer_name'] = new_name
                                    i['balance'] = new_balance
                                    i['term_months'] = new_term
                                    i['interest_rate'] = new_rate

                                    print("Cập nhật sổ tiết kiệm thành công")

                        else :
                            print("Sổ đã tất toán, không thể cập nhật")

                if not found :
                    print("Không tìm thấy mã sổ tiết kiệm")
        case "4" :
            tim_thay = False
            ms_p = input("nhập mã sổ cần tất toán / xoá").strip().upper()
            for i in saving_accounts :
                if i['account_id'] == ms_p :
                    i['status'] = 'closed'
                    print("đã tất toán sổ")
                    tim_thay = True
            if not tim_thay :
                print("không tìm thấy mã sổ cần tất toán")
        case "5" :
            tim_thay = False
            ma_so = input("Nhập mã sổ tiết kiệm cần tính lãi:").strip().upper()
            for i in saving_accounts :
                if i['account_id'] == ma_so :
                    if i['status'] == 'active' :
                        tienlai = i['balance'] * i["interest_rate"] / 100 * i["term_months"] /12 
                        tongtien = i["balance"] + tienlai
                        print("tiền lãi ",tienlai)
                        print("tổng tiền sau khi nhận được là",tongtien)
                        tim_thay = True
                    else :
                        print("sổ đã tất toán")
            if not tim_thay :
                print("không tìm thấy mã sổ cần tất toán")  
        case "6" :
            tim_thay = False
            m_sp = input("Nhập mã sổ tiết kiệm cần kiểm tra:").strip().upper()
            so_thang =int(input("Nhập số tháng thực gửi:"))
            for i in saving_accounts :
                if i["account_id"] == m_sp :
                    if i["status"] == 'active' :
                        tim_thay = True
                        if so_thang <=0 :
                            print("số tháng không được nhỏ hơn 0")
                        else :   
                            if so_thang < i["term_months"] :
                                tien_lai = i["balance"] * 0.5 /100 * so_thang /12 
                                tongtien = i["balance"] + tien_lai
                                print("tiền lãi nhận được",tien_lai)
                                print('tổng tiền sau khi nhận được',tongtien)
                                print("rút tiền trước hạn")
                            else :
                                tien_lai = i["balance"] * i["interest_rate"] /100 * so_thang /12 
                                tongtien = i["balance"] + tien_lai
                                print("tiền lại nhận được",tien_lai)
                                print("tổng tiền nhận dược",tongtien)
                                print("rút tiền đúng hạn")
                    else :
                        print("sỏ dã được tất toán rồi")
            if not tim_thay :
                print("không tìm thấy mã sổ cần kiểm tra")

        case "7" :
            print("thoát chương trình")
            break
        case _ :
            print("chỉ được chọn từ 1 -7 ")