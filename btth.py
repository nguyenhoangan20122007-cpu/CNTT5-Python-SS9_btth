branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True : 
    choice = input('''
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): ''')
    
    if not choice.isdigit() :
        print('[Lỗi] Lựa chọn không hợp lệ ! Vui lòng nhập số từ 1 - 4 !')
        continue

    choice = int(choice)

    if choice == 4 :
        print('Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!')
        break
    
    elif choice == 1:
        print('--- BÁO CÁO DOANH THU TỔNG HỢP ---')
        print(f"{'Tên Cơ Sở':25} | {'Doanh Thu':12} | {'Trạng Thái'}")
        print('-' * 58)
        for i in range(len(branch_names)):
            if target_achieved[i] == True:
                status = 'Đạt'
            else:
                status = 'Không Đạt'
            print(f'{branch_names[i]:25} | {daily_revenues[i]:12} | {status}')
        print('-' * 58)
        print(f'TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues)} VND')

    elif choice == 2:
        print('--- THỐNG KÊ CƠ SỞ NỔI BẬT ---')
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        print(f"Cơ sở có doanh thu cao nhất : {branch_names[max_index]} ({max_revenue:,} VNĐ)")
        print(f"Cơ sở có doanh thu thấp nhất :  {branch_names[min_index]} ({min_revenue:,} VNĐ)")

    elif choice == 3 :
        print('--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---')
        failed_branches = []

        for i in range(len(branch_names)):
            if target_achieved[i] == False :
                failed_branches.append(branch_names[i])
        print(failed_branches)
        
    else : 
        print('[Lỗi] Lựa chọn không hợp lệ ! Vui lòng nhập số từ 1 - 4 !')