# ui/console.py
from nghiep_vu.quan_ly import HeThongQuanLy
from nghiep_vu.mock_data import tao_du_lieu_mau 
from cau_hinh import la_mat_khau_hop_le, TEN_DAC_TINH
from thuc_the.entities import TrangThai, ChiTietDonHang, DonHang, QuyenTruyCap ,KhachHang ,NhanVienGiaoHang,TaiKhoan, SanPham, DacTinhDeVo,DacTinhGiaTriCao

def menu(quyen_hien_tai):
    print("\n===================== MENU HỆ THỐNG ============================")
    print("1. Thêm một đơn hàng")
    print("2. Xuất danh sách đơn hàng theo trạng thái")
    print("3. Xuất danh sách khách hàng")
    print("4. Xuất danh sách sản phẩm")
    print("5. Xuất danh sách nhân viên")
    print("6. Tra cứu tiến độ và lịch sử đơn hàng")
    print("7. Cập nhật trạng thái đơn hàng")
    print("8. Cập nhật thông tin khách hàng")
    print("9. Cập nhật thông tin đơn hàng")
    print("10. Thay đổi mật khẩu tài khoản")
    # Chỉ in các menu nhạy cảm nếu là Admin
    if quyen_hien_tai == QuyenTruyCap.ADMIN:
        print("--- Chức năng dành riêng cho Quản trị viên ---")
        print("11. Thống kê doanh thu")
        print("12. Xóa khách hàng")
        print("13. Xóa sản phẩm")
        print("14. Xóa nhân viên")
        print("15. Xóa đơn hàng")
        print("16. Xuất danh sách tài khoản")
        print("17. Bật môi trường TEST (Sinh dữ liệu random)")
        print("18. Bật môi trường THẬT (Khôi phục dữ liệu)")
        print("19. Thống kê tỷ lệ giao thành công")
        print("20. Thêm khách hàng")
        print("21. Thêm nhân viên")
        print("22. Thêm một tài khoản")
        print("23. Thêm một sản phẩm")
        
    print("0. Đăng xuất / Kết thúc hệ thống")

def run_app():
    try:
        hs = HeThongQuanLy()
        print("[*] Hệ thống khởi động thành công và đã nạp dữ liệu!")
    except (FileNotFoundError, PermissionError, ValueError) as e:
        print(e)
        print("[!] Không thể khởi động, hãy kiểm tra lại các file trong thư mục data")
        hs = None

    tai_khoan_hien_tai = None
    dem = 0 
    while hs is not None:
        # nếu chưa có tài khoản thì bắt phải đăng nhập tài khoản
        if tai_khoan_hien_tai is None:
            print("\n---- HÃY CHỌN CÁC LỰA CHỌN SAU ---")
            print("1. Đã có tài khoản")
            print("2. Chưa có tài khoản")
            chon = input("Vui lòng nhập lựa chọn của bạn : ")
            if chon == "1":
                if dem>=3:
                    print("\n[!] Lỗi : bạn đã nhập quá 3 lần , hệ thống tự động khóa chương trình")
                    break
                print("="*50)
                print("ĐĂNG NHẬP HỆ THỐNG GIAO HÀNG")
                print("="*50)
                user = input("Nhập tên tài khoản đănh nhập : ").strip()
                pwd = input("Nhập mật khẩu tài khoản đăng nhập : ").strip()
                # kiểm tra xem xem đăng nhập tài khoản có đúng không
                try:
                    tai_khoan_hien_tai = hs.dang_nhap(user,pwd)
                    print(f"[->] Đã đăng nhập tài khoản thành công với tên đăng nhập là {user}")
                    dem = 0
                except ValueError as e:
                    print(f"{e}")
                    dem += 1 # 2. Cộng biến đếm ngay khi có lỗi
                    print(f"[*] Cảnh báo: Bạn còn {3 - dem} lần thử.")
                    continue 
            elif chon == "2":
                try:
                    ten_dang_nhap = input("Nhập tên tài khoản đăng nhập muốn tạo : ").strip()
                    mat_khau = input("Nhập mật khẩu cho tài khoản của bạn : ").strip()
                    tk_moi = TaiKhoan(ten_dang_nhap,mat_khau,QuyenTruyCap.ADMIN)
                    hs.them_tai_khoan(tk_moi)
                    print("[->] Đã tạo Admin thành công. Hệ thống tự động đăng nhập...")
                    tai_khoan_hien_tai  = tk_moi 
                except ValueError as e:
                    print(e)
            else :
                print("Lựa chọn không hợp lệ")
            if tai_khoan_hien_tai is None:
                continue
            
        menu(tai_khoan_hien_tai.quyen_truy_cap)
        chon = input("Vui lòng chọn chức năng bạn muốn thực hiện (0-21): ").strip()
        chuc_nang_admin = ["11", "12", "13", "14", "15", "16", "17","18","19","20","21","22","23"]

        if chon in chuc_nang_admin and tai_khoan_hien_tai.quyen_truy_cap != QuyenTruyCap.ADMIN:
            print(f"[!] Lỗi : quyền tài khoản hiện tại là {tai_khoan_hien_tai.quyen_truy_cap.value}, không có quyền thực hiện các chức năng này")
            continue
        
        if chon == "1":
            print("\n--- THÊM ĐƠN HÀNG MỚI ---")
            try:
                ma_dh = input("Nhập mã đơn hàng (VD: DH006): ").strip()
                ma_kh = input("Nhập mã khách hàng (VD: KH001): ").strip()
                kh = hs.tim_khach_hang_theo_ma(ma_kh)
                
                khoang_cach = float(input("Nhập khoảng cách giao hàng (km): "))
                
                danh_sach_chi_tiet = []
                while True:
                    ma_sp = input("Nhập mã sản phẩm muốn mua (VD: SP1): ").strip()
                    sp = hs.tim_san_pham_theo_ma(ma_sp)
                    so_luong = int(input(f"Nhập số lượng cho {sp.ten_san_pham}: "))
                    
                    chi_tiet = ChiTietDonHang(san_pham=sp, so_luong=so_luong)
                    danh_sach_chi_tiet.append(chi_tiet)
                    
                    tiep_tuc = input("Bạn có muốn thêm sản phẩm khác vào đơn này không? (y/n): ").strip().lower()
                    if tiep_tuc != 'y':
                        break
                
                dh_moi = DonHang(ma_don_hang=ma_dh, khach_hang=kh, khoang_cach=khoang_cach, danh_sach_san_pham=danh_sach_chi_tiet)
                
                ma_nv = input("Nhập mã nhân viên giao hàng (bỏ trống nếu chưa muốn phân công): ").strip()
                if ma_nv:
                    nv = hs.tim_nhan_vien_theo_ma(ma_nv)
                    dh_moi.phan_cong_nhan_vien(nv)
                ket_qua = hs.them_don_hang(dh_moi)
                if ket_qua : 
                    dh_moi.cap_nhat_trang_thai(TrangThai.DA_XAC_NHAN)
                    dh_moi.cap_nhat_trang_thai(TrangThai.DANG_GIAO)
                
                #ket_qua = hs.them_don_hang(dh_moi)
                print(ket_qua)
                
            except ValueError as ve:
                print(ve)
            except Exception as e:
                print(f"[!] Lỗi nhập liệu: {e}")

        elif chon == "2":
            print("\n--- DANH SÁCH ĐƠN HÀNG THEO TRẠNG THÁI ---")
            danh_sach_trang_thai = [TrangThai.DANG_GIAO, TrangThai.THANH_CONG, TrangThai.DA_HUY, TrangThai.HOAN_TRA]
            
            for tt in danh_sach_trang_thai:
                print(f"\n>> Các đơn hàng trong trạng thái: {tt.value.upper()}")
                cac_don_hang = hs.loc_don_hang(trang_thai=tt)
                print("\n" + "=" * 60)
                print(f" {tt.value.upper()}  ({len(cac_don_hang)} đơn)")
                print("=" * 60)
                if not cac_don_hang:
                    print("  (Không có đơn hàng nào)")
                for dh in cac_don_hang:
                    print(dh.xuat_thong_tin_don_hang())
                    print("-" * 60)

        elif chon == "3":
            print("\n--- DANH SÁCH KHÁCH HÀNG ---")
            if not hs.danh_sach_khach_hang:
                print("Hệ thống chưa có khách hàng nào.")
            for kh in hs.danh_sach_khach_hang:
                print("-" * 30)
                print(kh.xuat_thong_tin_khach_hang(), end="")

        elif chon == "4":
            print("\n--- DANH SÁCH SẢN PHẨM ---")
            if not hs.danh_sach_san_pham:
                print("Hệ thống chưa có sản phẩm nào.")
            for sp in hs.danh_sach_san_pham:
                print("-" * 30)
                print(sp.xuat_thong_tin_san_pham(), end="")

        elif chon == "5":
            print("\n--- DANH SÁCH NHÂN VIÊN ---")
            if not hs.danh_sach_nhan_vien:
                print("Hệ thống chưa có nhân viên nào.")
            for nv in hs.danh_sach_nhan_vien:
                print("-" * 30)
                print(nv.xuat_thong_tin_nhan_vien(), end="")

        elif chon == "11":
            print("\n--- THỐNG KÊ DOANH THU THEO SẢN PHẨM ---")
            doanh_thu = hs.thong_ke_doanh_thu()
            if not doanh_thu:
                print("Chưa có doanh thu từ các đơn hàng giao thành công.")
            else:
                tong_doanh_thu = 0
                for ma_sp, tien in doanh_thu.items():
                    print(f" - Sản phẩm {ma_sp}: {tien:,.0f} VND")
                    tong_doanh_thu += tien
                print("-" * 30)
                print(f"Tổng doanh thu toàn hệ thống: {tong_doanh_thu:,.0f} VND")

        elif chon == "19":
            print("\n--- THỐNG KÊ TỶ LỆ GIAO THÀNH CÔNG ---")
            ty_le = hs.thong_ke_ty_le_giao()
            print(f"Tỷ lệ giao hàng thành công: {ty_le:.2f}%")

        elif chon == "6":
            print("\n--- TRA CỨU TIẾN ĐỘ VÀ LỊCH SỬ ĐƠN HÀNG ---")
            ma_dh = input("Nhập mã đơn hàng cần tra cứu (VD: DH001): ").strip()
            try:
                dh = hs.tim_don_hang_theo_ma(ma_dh)
                print("-" * 50)
                print(f"[*] THÔNG TIN CƠ BẢN:")
                print(f" - Mã đơn hàng         : {dh.ma_don_hang}")
                print(f" - Tên khách hàng      : {dh.khach_hang.ten_khach_hang}")
                print(f" - Nhân viên giao      : {dh.nhan_vien_giao_hang.ten_nhan_vien if dh.nhan_vien_giao_hang else 'Chưa phân công'}")
                print(f" - Trạng thái HIỆN TẠI : {dh.trang_thai.value.upper()}")
                
                print("\n[*] LỊCH SỬ CẬP NHẬT CHI TIẾT:")
                for index, (thoi_gian, trang_thai) in enumerate(dh.lich_su_cap_nhat):
                    tg_str = thoi_gian.strftime('%d/%m/%Y %H:%M:%S')
                    mui_ten = " └─>" if index > 0 else " ├──"
                    print(f"{mui_ten} [{tg_str}] : Đã chuyển sang '{trang_thai.value}'")
                print("-" * 50)
            except ValueError as e:
                print(e)

        elif chon == "12":
            print("\n--- XÓA KHÁCH HÀNG ---")
            ma_kh = input("Nhập mã khách hàng cần xóa (VD: KH001): ").strip()
            try:
                ket_qua = hs.xoa_khach_hang(ma_kh)
                print(ket_qua)
            except ValueError as e:
                print(e)

        elif chon == "13":
            print("\n--- XÓA SẢN PHẨM ---")
            ma_sp = input("Nhập mã sản phẩm cần xóa (VD: SP01): ").strip()
            try:
                ket_qua = hs.xoa_san_pham(ma_sp)
                print(ket_qua)
            except ValueError as e:
                print(e)

        elif chon == "14":
            print("\n--- XÓA NHÂN VIÊN ---")
            ma_nv = input("Nhập mã nhân viên cần xóa (VD: NV01): ").strip()
            try:
                ket_qua = hs.xoa_nhan_vien(ma_nv)
                print(ket_qua)
            except ValueError as e:
                print(e)

        elif chon == "15":
            print("\n--- XÓA ĐƠN HÀNG ---")
            ma_dh = input("Nhập mã đơn hàng cần xóa (chỉ áp dụng đơn 'Đã hủy'): ").strip()
            try:
                hs.xoa_don_hang(ma_dh)
                print(f"[->] Đã xóa thành công đơn hàng {ma_dh} khỏi hệ thống.")
            except ValueError as e:
                print(e)
        elif chon =="16":
            print("\n------ DANH SÁCH TÀI KHOẢN ----------")
            for tk in hs.danh_sach_tai_khoan:
                print("-"*37)
                print(tk.xuat_thong_tin_tai_khoan(),end="")

        elif chon == "17":
            print("\n--- CHẠY DỮ LIỆU TẠO BẰNG RANDOM (MÔI TRƯỜNG TEST) ---")
            try:
                tao_du_lieu_mau("du_lieu_ngau_nhien")
                hs.db_folder = "du_lieu_ngau_nhien"
                hs.tai_du_lieu_len()
                print("[->] Đã chuyển đổi thành công! Hiện bạn đang thao tác trên DỮ LIỆU MẪU.")
                print("     Mọi thao tác Thêm/Xóa/Sửa lúc này sẽ không ảnh hưởng tới dữ liệu gốc.")
                tai_khoan_hien_tai = None
                continue
            except Exception as e:
                print(f"[!] Quá trình sinh dữ liệu thất bại: {e}")

        elif chon == "18":
            print("\n--- KHÔI PHỤC DỮ LIỆU GỐC (MÔI TRƯỜNG PROD) ---")
            try:
                hs.db_folder = "data"
                hs.tai_du_lieu_len()
                print("[->] Đã khôi phục và chuyển về không gian làm việc DỮ LIỆU GỐC!")
            except Exception as e:
                print(f"[!] Quá trình khôi phục thất bại: {e}")
        elif chon == "7":
            print("\n--- CẬP NHẬT TRẠNG THÁI ĐƠN HÀNG ---")
            ma_don_hang_can_cap_nhat = input("Vui lòng nhập mã đơn hàng muốn cập nhật trạng thái (VD : DH001) : ").strip()
            try:
                dh = hs.tim_don_hang_theo_ma(ma_don_hang_can_cap_nhat)
                if dh.trang_thai in DonHang.TRANG_THAI_KET_THUC:
                    print(f"[!] Lỗi : đơn hàng {ma_don_hang_can_cap_nhat} này đã ở trạng thái {dh.trang_thai.value}")
                    continue

                trang_thai_moi = input("Vui lòng nhập trạng thái mới : ").strip()
                dh.cap_nhat_trang_thai(trang_thai_moi)
                hs.luu_du_lieu()
                print(f"[->] Đã cập nhật thành công đơn hàng {ma_don_hang_can_cap_nhat} sang trạng thái {trang_thai_moi}")
            except ValueError as e:
                print(e)
        elif chon == "20":
            print("\n--- THÊM MỘT KHÁCH HÀNG ---")
            try:
                ma_khach_hang = input("Nhập mã khách hàng muốn thêm vào (VD: KH100) : ").strip()
                ten_khach_hang = input("Nhập họ và tên khách hàng : ").strip()
                so_dien_thoai = input("Nhập số điện thoại : ").strip()
                dia_chi = input("Nhập địa chỉ : ")

                kh_moi = KhachHang(ma_khach_hang,ten_khach_hang,so_dien_thoai,dia_chi)
                ket_qua = hs.them_khach_hang(kh_moi)
                print(ket_qua)
            except ValueError as e:
                print(e) 
        elif chon =="21":
            print("\n--- THÊM MỘT NHÂN VIÊN ---")
            try:
                ma_nhan_vien = input("Nhập mã nhân viên muốn thêm vào (VD : NV100) : ").strip()
                ten_nhan_vien = input("Nhập họ và tên nhân viên : ").strip()
                so_don_dang_giao  = int(input("Nhập số đơn đang giao : "))
                gioi_han_don_hang = int(input("Nhập giới hạn đơn hàng : "))

                nv_moi = NhanVienGiaoHang(ma_nhan_vien, ten_nhan_vien, so_don_dang_giao, gioi_han_don_hang)
                ket_qua = hs.them_nhan_vien(nv_moi) 
                print(ket_qua)
            except ValueError as e:
                print(e)
        elif chon =="22":
            print("\n--- THÊM MỘT TÀI KHOẢN ---")
            try:
                ten_dang_nhap = input("Nhập tên đăng nhập : ").strip()
                mat_khau = input("Nhập mật khẩu : ").strip()
                print(" Chọn quyền truy cập:")
                print(" 1. Quản trị viên")
                print(" 2. Nhân viên")
                chon_quyen = input(" Lựa chọn (1 hoặc 2): ").strip()
                quyen_truy_cap = QuyenTruyCap.ADMIN if chon_quyen == "1" else QuyenTruyCap.NHAN_VIEN

                tk_moi = TaiKhoan(ten_dang_nhap, mat_khau, quyen_truy_cap)
                ket_qua = hs.them_tai_khoan(tk_moi)
                print(ket_qua)
            except ValueError as e:
                print(e)
        elif chon == "23":
            print("\n--- THÊM MỘT SẢN PHẨM ---")
            try:
                ma_san_pham = input("Nhập mã sản phẩm (VD: SP01) : ").strip()
                ten_san_pham = input("Nhập tên sản phẩm : ").strip()
                gia_ban = float(input("Nhập giá bán : "))
                trong_luong = float(input("Nhập trọng lượng : "))
                san_pham_moi = SanPham(ma_san_pham, ten_san_pham, gia_ban, trong_luong)
                print("\n Chọn đặc tính cho sản phẩm:")
                print(" 0. Không có đặc tính đặc biệt")
                print(" 1. Đặc tính Dễ vỡ")
                print(" 2. Đặc tính Giá trị cao")
                print(" 3. Cả 2 đặc tính trên")
                chon_dt = input(" Lựa chọn (0-3): ").strip()
                
                if chon_dt == "1":
                    san_pham_moi.them_dac_tinh(DacTinhDeVo())
                elif chon_dt == "2":
                    san_pham_moi.them_dac_tinh(DacTinhGiaTriCao())
                elif chon_dt == "3":
                    san_pham_moi.them_dac_tinh(DacTinhDeVo())
                    san_pham_moi.them_dac_tinh(DacTinhGiaTriCao())
                ket_qua = hs.them_san_pham(san_pham_moi)
                print(ket_qua)
            except ValueError as e:
                print(e)
        elif chon =="10":
            print("\n--- THAY ĐỔI MẬT KHẨU TÀI KHOẢN ---")
            ten_dang_nhap = tai_khoan_hien_tai.ten_dang_nhap
            print(f"Đang thao tác trên tài khoản {ten_dang_nhap}")
            so_lan_thu = 0
            so_lan_gioi_han = 3
            while so_lan_thu < so_lan_gioi_han:
                try:
                    mat_khau_cu = input("Vui lòng nhập mật khẩu cũ : ").strip()
                    mat_khau_moi = input("Nhập mật khẩu mới : ").strip()
                    xac_nhan_mat_khau = input("Xác nhận lại mật khẩu mới : ").strip()
                    if mat_khau_moi != xac_nhan_mat_khau :
                        raise ValueError("[!] Lỗi : xác nhận mật khẩu mới không trùng khớp")
                    
                    ket_qua = hs.thay_doi_mat_khau(ten_dang_nhap,mat_khau_cu,mat_khau_moi)
                    tai_khoan_hien_tai.mat_khau_hash = mat_khau_moi
                    print(ket_qua)
                    continue
                except ValueError as e:
                    print(e)
                    so_lan_thu += 1
                    so_lan_con_lai = so_lan_gioi_han - so_lan_thu
                    if so_lan_thu > 0:
                        print(f"[*] Bạn còn {so_lan_con_lai} thử nữa ")
                    else:
                        print("[!] Lỗi : Đã vượt quá số lần thử . Hủy thao tác thay đổi mật khẩu")
        elif chon =="8":
            try:
                ma_khach_hang = input("Vui lòng nhập mã khách hàng muốn cập nhật : ")
                ten_khach_hang = input("Vui lòng nhập tên khách hàng mới : ")
                so_dien_thoai = input("Vui lòng nhập số điện thoại mới : ")
                dia_chi = input("Vui lòng nhập địa chỉ mới : ")
                kh = KhachHang(ma_khach_hang,ten_khach_hang,so_dien_thoai,dia_chi)
                kq = hs.update_khach_hang(kh)
                print(kq) 
            except ValueError as e :
               print(f"[!] Lỗi : giá trị đầu vào không hợp lệ, {e}")
        elif chon =="9":
            try:
               ma_don_hang = input("Vui lòng nhập mã đơn hàng muốn cập nhật : ")
               khoang_cach_moi = float(input("Vui lòng nhập khoảng cách mới : "))
               kq = hs.update_don_hang(ma_don_hang,khoang_cach_moi)    
               print(kq)
            except ValueError as e :
                print(f"[!] Lỗi : giá trị đầu không hợp lệ ,{e}")



        elif chon == "0":
            print("\n1.Đăng xuất tài khoản hiện tại")
            print("2. Tắt hoàn toàn hệ thống")
            xac_nhan = input("Lựa chọn của bạn : ").strip()
            if xac_nhan == "1":
                tai_khoan_hien_tai = None
                print("[*] Đã đăng xuất tài khoản thành công")
                continue
            else:
                print("\n Kết thúc chương trình. Tạm biệt!!!")
                break 
        else:
            print("\n[!] Lựa chọn không hợp lệ, vui lòng chọn từ 0 đến 23.")
            
        input("\n... Nhấn Enter để tiếp tục ...")