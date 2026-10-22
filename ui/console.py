# ui/console.py
from services.quan_ly import HeThongQuanLy
from services.mock_data import tao_du_lieu_mau
from models.entities import TrangThai, ChiTietDonHang, DonHang

def menu():
    print("===================== MENU CHƯƠNG TRÌNH THỰC THI MẪU TRÊN CONSOLE ============================")
    print("1. Thêm một đơn hàng")
    print("2. Xuất danh sách các đơn hàng đang ở các trạng thái: 'Đang giao','Thành công', 'Hủy đơn','Trả hàng'")
    print("3. Xuất danh sách các khách hàng")
    print("4. Xuất danh sách các sản phẩm")
    print("5. Xuất danh sách các nhân viên")
    print("6. Thống kê doanh thu")
    print("7. Thống kê tỷ lệ giao thành công")
    print("8. Tra cứu tiến độ và lịch sử cập nhật của 1 đơn hàng")
    print("9. Xóa khách hàng")
    print("10. Xóa sản phẩm")
    print("11. Xóa nhân viên")
    print("12. Xóa đơn hàng (chỉ áp dụng với đơn đã hủy)")
    print("13. Bật môi trường TEST: Sinh dữ liệu mẫu và chạy")
    print("14. Bật môi trường THẬT: Khôi phục lại dữ liệu gốc")
    print("0. Kết thúc hệ thống")

def run_app():
    try:
        hs = HeThongQuanLy()
        print("[*] Hệ thống khởi động thành công và đã nạp dữ liệu!")
    except (FileNotFoundError, PermissionError, ValueError) as e:
        print(e)
        print("[!] Không thể khởi động, hãy kiểm tra lại các file trong thư mục data")
        hs = None

    while hs is not None:
        menu()
        chon = input("Vui lòng chọn chức năng bạn muốn thực hiện (0-14): ").strip()
        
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
                    hs.luu_du_lieu()
                    dh_moi.cap_nhat_trang_thai(TrangThai.DA_XAC_NHAN)
                    dh_moi.cap_nhat_trang_thai(TrangThai.DANG_GIAO)
                
                ket_qua = hs.them_don_hang(dh_moi)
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

        elif chon == "6":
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

        elif chon == "7":
            print("\n--- THỐNG KÊ TỶ LỆ GIAO THÀNH CÔNG ---")
            ty_le = hs.thong_ke_ty_le_giao()
            print(f"Tỷ lệ giao hàng thành công: {ty_le:.2f}%")

        elif chon == "8":
            print("\n--- TRA CỨU TIẾN ĐỘ VÀ LỊCH SỬ ĐƠN HÀNG ---")
            ma_dh = input("Nhập mã đơn hàng cần tra cứu (VD: DH001): ").strip()
            try:
                dh = hs.tim_don_hang_theo_ma(ma_dh)
                print("-" * 50)
                print(f"[*] THÔNG TIN CƠ BẢN:")
                print(f" - Mã đơn hàng      : {dh.ma_don_hang}")
                print(f" - Tên khách hàng   : {dh.khach_hang.ten_khach_hang}")
                print(f" - Nhân viên giao   : {dh.nhan_vien_giao_hang.ten_nhan_vien if dh.nhan_vien_giao_hang else 'Chưa phân công'}")
                print(f" - Trạng thái HIỆN TẠI : {dh.trang_thai.value.upper()}")
                
                print("\n[*] LỊCH SỬ CẬP NHẬT CHI TIẾT:")
                for index, (thoi_gian, trang_thai) in enumerate(dh.lich_su_cap_nhat):
                    tg_str = thoi_gian.strftime('%d/%m/%Y %H:%M:%S')
                    mui_ten = " └─>" if index > 0 else " ├──"
                    print(f"{mui_ten} [{tg_str}] : Đã chuyển sang '{trang_thai.value}'")
                print("-" * 50)
            except ValueError as e:
                print(e)

        elif chon == "9":
            print("\n--- XÓA KHÁCH HÀNG ---")
            ma_kh = input("Nhập mã khách hàng cần xóa (VD: KH001): ").strip()
            try:
                ket_qua = hs.xoa_khach_hang(ma_kh)
                print(ket_qua)
            except ValueError as e:
                print(e)

        elif chon == "10":
            print("\n--- XÓA SẢN PHẨM ---")
            ma_sp = input("Nhập mã sản phẩm cần xóa (VD: SP01): ").strip()
            try:
                ket_qua = hs.xoa_san_pham(ma_sp)
                print(ket_qua)
            except ValueError as e:
                print(e)

        elif chon == "11":
            print("\n--- XÓA NHÂN VIÊN ---")
            ma_nv = input("Nhập mã nhân viên cần xóa (VD: NV01): ").strip()
            try:
                ket_qua = hs.xoa_nhan_vien(ma_nv)
                print(ket_qua)
            except ValueError as e:
                print(e)

        elif chon == "12":
            print("\n--- XÓA ĐƠN HÀNG ---")
            ma_dh = input("Nhập mã đơn hàng cần xóa (chỉ áp dụng đơn 'Đã hủy'): ").strip()
            try:
                hs.xoa_don_hang(ma_dh)
                print(f"[->] Đã xóa thành công đơn hàng {ma_dh} khỏi hệ thống.")
            except ValueError as e:
                print(e)

        elif chon == "13":
            print("\n--- CHẠY DỮ LIỆU TẠO BẰNG RANDOM (MÔI TRƯỜNG TEST) ---")
            try:
                tao_du_lieu_mau("data_mau")
                hs.db_folder = "data_mau"
                hs.tai_du_lieu_len()
                print("[->] Đã chuyển đổi thành công! Hiện bạn đang thao tác trên DỮ LIỆU MẪU.")
                print("     Mọi thao tác Thêm/Xóa/Sửa lúc này sẽ không ảnh hưởng tới dữ liệu gốc.")
            except Exception as e:
                print(f"[!] Quá trình sinh dữ liệu thất bại: {e}")

        elif chon == "14":
            print("\n--- KHÔI PHỤC DỮ LIỆU GỐC (MÔI TRƯỜNG PROD) ---")
            try:
                hs.db_folder = "data"
                hs.tai_du_lieu_len()
                print("[->] Đã khôi phục và chuyển về không gian làm việc DỮ LIỆU GỐC!")
            except Exception as e:
                print(f"[!] Quá trình khôi phục thất bại: {e}")

        elif chon == "0":
            print("\n[*] Đã kết thúc chương trình. Tạm biệt!")
            break

        else:
            print("\n[!] Lựa chọn không hợp lệ, vui lòng chọn từ 0 đến 14.")
            
        input("\n... Nhấn Enter để tiếp tục ...")