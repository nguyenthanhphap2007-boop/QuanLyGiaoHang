# services/quan_ly.py
import os
import re
from datetime import datetime, date
from cau_hinh import la_mat_khau_hop_le,kiem_tra_mat_khau
from luu_tru.file_io import DuLieu
from thuc_the.entities import (
    KhachHang,
    SanPham,
    DacTinhDeVo,
    DacTinhGiaTriCao,
    NhanVienGiaoHang,
    ChiTietDonHang,
    DonHang,
    TrangThai,
    QuyenTruyCap,
    TaiKhoan
)


class HeThongQuanLy:
    def __init__(self, db_folder="du_lieu_goc"):
        self.db_folder = db_folder
        os.makedirs(self.db_folder, exist_ok=True)

        self.__danh_sach_don_hang: list[DonHang] = []
        self.__danh_sach_nhan_vien: list[NhanVienGiaoHang] = []
        self.__danh_sach_khach_hang: list[KhachHang] = []
        self.__danh_sach_san_pham: list[SanPham] = []
        self.__danh_sach_tai_khoan : list[TaiKhoan] = []

        self.tai_du_lieu_len()
        
    
    @property
    def danh_sach_don_hang(self):
        return list(self.__danh_sach_don_hang)

    @property 
    def danh_sach_nhan_vien(self):
        return list(self.__danh_sach_nhan_vien)

    @property 
    def danh_sach_khach_hang(self):
        return list(self.__danh_sach_khach_hang)

    @property 
    def danh_sach_san_pham(self):
        return list(self.__danh_sach_san_pham)

    @property
    def danh_sach_tai_khoan(self):
        return list(self.__danh_sach_tai_khoan)

    def lay_duong_dan_file(self, ten_file_goc):
        file_out = f"{self.db_folder}/{ten_file_goc}_out.json"
        file_goc = f"{self.db_folder}/{ten_file_goc}.json"
        if os.path.exists(file_out):
            return file_out
        return file_goc

    def doc_danh_sach(self, ten_file_goc):
        du_lieu = DuLieu.doc_file_json(self.lay_duong_dan_file(ten_file_goc), [])
        if not isinstance(du_lieu, list):
            raise ValueError(f"[!] Lỗi: file '{ten_file_goc}' phải chứa một danh sách (bắt đầu bằng ngoặc vuông [])")
        return du_lieu

    def luu_du_lieu(self):
        DuLieu.ghi_file_json([k.to_dict() for k in self.__danh_sach_khach_hang], f"{self.db_folder}/khach_hang_out.json")
        DuLieu.ghi_file_json([sp.to_dict() for sp in self.__danh_sach_san_pham], f"{self.db_folder}/san_pham_out.json")
        DuLieu.ghi_file_json([nv.to_dict() for nv in self.__danh_sach_nhan_vien], f"{self.db_folder}/nhan_vien_out.json")
        DuLieu.ghi_file_json([dh.to_dict() for dh in self.__danh_sach_don_hang], f"{self.db_folder}/don_hang_out.json")
        DuLieu.ghi_file_json([tk.to_dict() for tk in self.__danh_sach_tai_khoan],f"{self.db_folder}/tai_khoan_out.json")

    def tai_du_lieu_len(self):
        try:
            self.__danh_sach_don_hang.clear()
            self.__danh_sach_khach_hang.clear()
            self.__danh_sach_nhan_vien.clear()
            self.__danh_sach_san_pham.clear()
            self.__danh_sach_tai_khoan.clear()

            # 1. KhachHang
            for kh in self.doc_danh_sach("khach_hang"):
                self.__danh_sach_khach_hang.append(KhachHang(kh["ma_khach_hang"], kh["ten_khach_hang"], kh["so_dien_thoai"], kh["dia_chi"]))

            # 2. SanPham
            for sp in self.doc_danh_sach("san_pham"):
                san_pham = SanPham(sp["ma_san_pham"], sp["ten_san_pham"], sp["gia_ban"], sp["trong_luong"])
                if "DacTinhDeVo" in sp["dac_tinh"]: san_pham.them_dac_tinh(DacTinhDeVo())
                if "DacTinhGiaTriCao" in sp["dac_tinh"]: san_pham.them_dac_tinh(DacTinhGiaTriCao())
                self.__danh_sach_san_pham.append(san_pham)

            # 3. NhanVienGiaoHang
            for nv in self.doc_danh_sach("nhan_vien"):
                self.__danh_sach_nhan_vien.append(NhanVienGiaoHang(nv["ma_nhan_vien"], nv["ten_nhan_vien"], nv["so_don_dang_giao"], nv["gioi_han_don_hang"]))

            # 4. DonHang
            for dh in self.doc_danh_sach("don_hang"):
                kh = self.tim_khach_hang_theo_ma(dh["ma_khach_hang"])
                ma_nv = dh.get("ma_nhan_vien")
                nv = self.tim_nhan_vien_theo_ma(ma_nv) if ma_nv else None

                chi_tiet_don_hang = []
                for ct in dh.get("danh_sach_san_pham", []):
                    sp = self.tim_san_pham_theo_ma(ct["ma_san_pham"])
                    chi_tiet = ChiTietDonHang(
                        san_pham=sp,
                        so_luong=ct["so_luong"],
                        don_gia=ct.get("don_gia"),
                        trong_luong=ct.get("trong_luong"),
                        phu_phi_don_vi=ct.get("phu_phi")
                    )
                    chi_tiet_don_hang.append(chi_tiet)

                dh_moi = DonHang(
                    ma_don_hang=dh["ma_don_hang"],
                    khach_hang=kh,
                    khoang_cach=dh["khoang_cach"],
                    danh_sach_san_pham=chi_tiet_don_hang,
                    trang_thai=dh["trang_thai"],
                    ngay_tao=dh.get("ngay_tao"),
                    lich_su=dh.get("lich_su")
                )
                if nv is not None:
                    dh_moi.khoi_phuc_nhan_vien(nv)
                self.__danh_sach_don_hang.append(dh_moi)

            # TaiKhoan
            for tk in self.doc_danh_sach("tai_khoan"):
                self.__danh_sach_tai_khoan.append(TaiKhoan(tk["ten_dang_nhap"],tk["mat_khau_hash"],tk["quyen_truy_cap"],da_bam=True))

        except (KeyError, TypeError, AttributeError) as e:
            raise ValueError(f"[!] Lỗi: Dữ liệu trong file bị thiếu hoặc sai trường dữ liệu ({type(e).__name__}: {e})")

    # hàm xác thực tài khoản đăng nhập
    def dang_nhap(self,ten_tai_khoan:str,mat_khau:str)->TaiKhoan:
        for tk in self.__danh_sach_tai_khoan:
            if tk.ten_dang_nhap == ten_tai_khoan.strip() and kiem_tra_mat_khau(mat_khau,tk.mat_khau_hash):
                return tk 
        raise ValueError("[!] Lỗi : tên đăng nhập hoặc mật khẩu không đúng")

    # hàm thay đổi mật khẩu 
    def thay_doi_mat_khau(self,ten_tai_khoan:str,mat_khau_cu:str,mat_khau_moi:str)->str:
        tk_can_doi = None
        for tk in self.__danh_sach_tai_khoan:
            if tk.ten_dang_nhap == ten_tai_khoan:
                tk_can_doi = tk
                break
        if tk_can_doi is None:
            raise ValueError("[!] Lỗi : tài khoản không tồn tại")
        if not la_mat_khau_hop_le(mat_khau_moi):
            raise ValueError("[!] Lỗi : mật khẩu mới không đúng theo quy tắc đặt mật khẩu")
        # kiểm tra mật khẩu cũ
        if not kiem_tra_mat_khau(mat_khau_cu,tk_can_doi.mat_khau_hash):
            raise ValueError("[!] Lỗi : mật khẩu không trùng khớp")
        tk_can_doi.mat_khau_hash = mat_khau_moi
        self.luu_du_lieu()

        return "[->] Thay đổi mật khẩu thành công"



    def them_don_hang(self, don_hang: DonHang) -> str:
        if don_hang.khoang_cach <= 0:
            raise ValueError("[!] Lỗi : khoảng cách giao hàng phải lớn hơn 0")
        if don_hang.khach_hang not in self.danh_sach_khach_hang:
            raise ValueError("[!] Lỗi : khách hàng chưa có trong hệ thống")
        if don_hang.nhan_vien_giao_hang is not None and don_hang.nhan_vien_giao_hang not in self.danh_sach_nhan_vien:
            raise ValueError("[!] Lỗi : nhân viên giao hàng chưa có trong hệ thống")

        for ct in don_hang.danh_sach_san_pham:
            if ct.san_pham not in self.__danh_sach_san_pham:
                raise ValueError(f"[!] Lỗi : sản phẩm {ct.san_pham.ma_san_pham} chưa có trong hệ thống")

        for dh in self.__danh_sach_don_hang:
            if dh.ma_don_hang.lower() == don_hang.ma_don_hang.lower():
                raise ValueError("[!] Lỗi : Mã đơn hàng này đã tồn tại rồi , không thể thêm vào được nữa")
        
        self.__danh_sach_don_hang.append(don_hang)
        self.luu_du_lieu()
        return f"[->] Đã thêm đơn hàng {don_hang.ma_don_hang} thành công"
    
    def them_tai_khoan(self, tai_khoan: TaiKhoan) -> str:
        for tk in self.__danh_sach_tai_khoan:
            if tk.ten_dang_nhap == tai_khoan.ten_dang_nhap:
                raise ValueError(f"[!] Lỗi : Tên đăng nhập '{tai_khoan.ten_dang_nhap}' đã tồn tại, không thể thêm.")
        
        self.__danh_sach_tai_khoan.append(tai_khoan)
        self.luu_du_lieu()
        return f"[->] Đã thêm tài khoản tên đăng nhập {tai_khoan.ten_dang_nhap} thành công"

    def tim_tai_khoan_theo_ten(self, ten_dang_nhap: str) -> TaiKhoan:
        ten = ten_dang_nhap.strip()
        if ten == "":
            raise ValueError("[!] Lỗi : Tên đăng nhập rỗng, không thể tìm kiếm.")
            
        for tk in self.__danh_sach_tai_khoan:
            if tk.ten_dang_nhap == ten:
                return tk
        raise ValueError(f"[!] Lỗi : Không tìm thấy tài khoản '{ten}' trong hệ thống.")
        
    def xoa_tai_khoan(self, ten_dang_nhap: str) -> str:
        # Bước 1: Gọi hàm tìm kiếm. Nếu không thấy, hàm tìm kiếm sẽ tự raise ValueError chặn lỗi
        tai_khoan_can_xoa = self.tim_tai_khoan_theo_ten(ten_dang_nhap)
        
        # Bước 2: Trực tiếp xóa đối tượng khỏi danh sách
        self.__danh_sach_tai_khoan.remove(tai_khoan_can_xoa)
        self.luu_du_lieu()
        
        return f"[->] Đã xóa thành công tài khoản: {ten_dang_nhap}"


    
    def them_khach_hang(self, khach_hang: KhachHang) -> str:
        if not re.fullmatch(r"0[35789]\d{8}", khach_hang.so_dien_thoai):
            raise ValueError("[!] Lỗi : số điện thoại phải là số di động 10 chữ số, bắt đầu bằng 03, 05, 07, 08 hoặc 09")
        for kh in self.__danh_sach_khach_hang:
            if kh.ma_khach_hang.lower() == khach_hang.ma_khach_hang.lower():
                raise ValueError("[!] Lỗi : Mã khách hàng này đã tồn tại rồi , không thể thêm được nữa")
            if kh.so_dien_thoai == khach_hang.so_dien_thoai:
                raise ValueError("[!] Lỗi : Số điện thoại này đã tồn tại rồi , không thể thêm vào được nữa")

        self.__danh_sach_khach_hang.append(khach_hang)
        self.luu_du_lieu()
        return f"[->] Đã thêm khách hàng mã {khach_hang.ma_khach_hang} với số điện thoại {khach_hang.so_dien_thoai} vào thành công"

    def them_san_pham(self, san_pham: SanPham) -> str:
        if san_pham.gia_ban <= 0:
            raise ValueError("[!] Lỗi : giá bán phải lớn hơn 0")
        for sp in self.__danh_sach_san_pham:
            if sp.ma_san_pham.lower() == san_pham.ma_san_pham.lower():
                raise ValueError("[!] Lỗi : sản phẩm này đã tồn tại trong danh sách sản phầm rồi , không thêm vào được nữa")
        self.__danh_sach_san_pham.append(san_pham)
        self.luu_du_lieu()
        return f"[->] Đã thêm sản phẩm mã {san_pham.ma_san_pham} vào thành công"

    def them_nhan_vien(self, nhan_vien: NhanVienGiaoHang) -> str:
        if nhan_vien.so_don_dang_giao > nhan_vien.gioi_han_don_hang:
            raise ValueError("[!] Lỗi : số đơn đang giao không được vượt quá giới hạn đơn hàng")
        for nv in self.__danh_sach_nhan_vien:
            if nv.ma_nhan_vien.lower() == nhan_vien.ma_nhan_vien.lower():
                raise ValueError("[!] Lỗi : mã nhân viên này đã tồn tại trong danh sách nhân viên rồi")
        self.__danh_sach_nhan_vien.append(nhan_vien)
        self.luu_du_lieu()
        return f"Đã thêm nhân viên {nhan_vien.ma_nhan_vien} thành công"

    def tim_khach_hang_theo_ma(self, ma_khach_hang: str) -> KhachHang:
        ma = ma_khach_hang.strip().lower()
        for kh in self.__danh_sach_khach_hang:
            if kh.ma_khach_hang.lower() == ma:
                return kh
        raise ValueError(f"[!] Lỗi : không tìm thấy khách hàng mã {ma} trong danh sách khách hàng")

    def xoa_khach_hang(self, ma_khach_hang: str) -> str:
        kh_can_xoa = self.tim_khach_hang_theo_ma(ma_khach_hang)
        for dh in self.__danh_sach_don_hang:
            if dh.khach_hang == kh_can_xoa:
                raise ValueError(f"[!] Lỗi : khách hàng còn đơn {dh.ma_don_hang}, không thể xóa được")
        self.__danh_sach_khach_hang.remove(kh_can_xoa)
        self.luu_du_lieu()
        return f"[->] Đã xóa thành công khách hàng mã {kh_can_xoa.ma_khach_hang} khỏi danh sách khách hàng"

    def tim_nhan_vien_theo_ma(self, ma_nhan_vien: str) -> NhanVienGiaoHang:
        ma = ma_nhan_vien.strip().lower()
        for nv in self.__danh_sach_nhan_vien:
            if nv.ma_nhan_vien.lower() == ma:
                return nv
        raise ValueError(f"[!] Lỗi : không tìm thấy nhân viên mã {ma} trong danh sách nhân viên")

    def xoa_nhan_vien(self, ma_nhan_vien: str) -> str:
        nv_can_xoa = self.tim_nhan_vien_theo_ma(ma_nhan_vien)
        for dh in self.__danh_sach_don_hang:
            if dh.nhan_vien_giao_hang == nv_can_xoa:
                raise ValueError(f"[!] Lỗi : nhân viên này còn đơn hàng đang giao {dh.ma_don_hang} , không thể xóa")
        self.__danh_sach_nhan_vien.remove(nv_can_xoa)
        self.luu_du_lieu()
        return f"[->] Đã xóa thành công nhân viên mã {nv_can_xoa.ma_nhan_vien} ra khỏi danh sách nhân viên"

    def tim_san_pham_theo_ma(self, ma_san_pham: str) -> SanPham:
        ma = ma_san_pham.strip().lower()
        for sp in self.__danh_sach_san_pham:
            if sp.ma_san_pham.lower() == ma:
                return sp
        raise ValueError(f"[!] Lỗi : không tìm thấy sản phẩm mã {ma} trong danh sách sản phẩm")

    def xoa_san_pham(self, ma_san_pham: str) -> str:
        sp_can_xoa = self.tim_san_pham_theo_ma(ma_san_pham)
        for dh in self.__danh_sach_don_hang:
            for ct in dh.danh_sach_san_pham:
                if ct.san_pham == sp_can_xoa:
                    raise ValueError(f"[!] Lỗi : sản phẩm này đang được giao ở đơn hàng mã {dh.ma_don_hang}, không thể xóa")
        self.__danh_sach_san_pham.remove(sp_can_xoa)
        self.luu_du_lieu()
        return f"[->] Đã xóa thành công sản phẩm mã {sp_can_xoa.ma_san_pham}"

    def update_khach_hang(self, new_khach_hang: KhachHang) -> str:
        if not re.fullmatch(r"0[35789]\d{8}", new_khach_hang.so_dien_thoai):
            raise ValueError("[!] Lỗi : số điện thoại phải là số di động 10 chữ số, bắt đầu bằng 03, 05, 07, 08 hoặc 09")
        kh_cu = self.tim_khach_hang_theo_ma(new_khach_hang.ma_khach_hang)
        for kh in self.__danh_sach_khach_hang:
            if kh is not kh_cu and kh.so_dien_thoai == new_khach_hang.so_dien_thoai:
                raise ValueError(f"[!] Lỗi : số điện thoại {kh.so_dien_thoai} đã thuộc về một khách hàng khác")
        kh_cu.ten_khach_hang = new_khach_hang.ten_khach_hang
        kh_cu.so_dien_thoai = new_khach_hang.so_dien_thoai
        kh_cu.dia_chi = new_khach_hang.dia_chi
        self.luu_du_lieu()
        return f"[->] Đã cập nhật thành công thông tin của khách hàng mã {kh_cu.ma_khach_hang}"

    def update_nhan_vien(self, new_nhan_vien: NhanVienGiaoHang) -> str:
        nv = self.tim_nhan_vien_theo_ma(new_nhan_vien.ma_nhan_vien)
        if new_nhan_vien.gioi_han_don_hang < nv.so_don_dang_giao:
            raise ValueError("[!] Lỗi : giới hạn mới nhỏ hơn số đơn nhân viên đang giao")
        nv.ten_nhan_vien = new_nhan_vien.ten_nhan_vien
        nv.gioi_han_don_hang = new_nhan_vien.gioi_han_don_hang
        self.luu_du_lieu()
        return f"[->] Đã cập nhật nhân viên {nv.ma_nhan_vien}"

    def update_san_pham(self, new_san_pham: SanPham) -> str:
        if new_san_pham.gia_ban <= 0:
            raise ValueError("[!] Lỗi : giá bán phải lớn hơn 0")
        for sp in self.__danh_sach_san_pham:
            if sp.ma_san_pham.lower() == new_san_pham.ma_san_pham.lower():
                sp.ten_san_pham = new_san_pham.ten_san_pham
                sp.gia_ban = new_san_pham.gia_ban
                sp.trong_luong = new_san_pham.trong_luong
                sp.dat_lai_dac_tinh(new_san_pham.danh_sach_dac_tinh)
                self.luu_du_lieu()
                return f"[->] Đã cập nhật thành công thông tin của sản phẩm mã {sp.ma_san_pham}"
        raise ValueError(f"[!] Lỗi : không có sản phầm mã {new_san_pham.ma_san_pham} trong danh sách sản phẩm để cập nhật thông tin")

    def update_don_hang(self,ma_don_hang:str,khoang_cach_moi:float)->str:
        dh = self.tim_don_hang_theo_ma(ma_don_hang)
        if dh.trang_thai != TrangThai.CHO_XAC_NHAN:
            raise ValueError("[!] Lỗi : chỉ có thể sửa khoảng cách khi mà đơn hàng trong trạng thái chờ xác nhận")

        if khoang_cach_moi <= 0:
            raise ValueError("[!] Lỗi : Khoảng cách phải lớn hơn 0")

        dh.khoang_cach = khoang_cach_moi
        self.luu_du_lieu()
        return  f"[->] Đã cập nhật khoảng cách cho đơn {ma_don_hang} thành {khoang_cach_moi} km"


    
    
    def dong_bo_so_don_dang_giao(self, ap_dung: bool = False) -> list:
        """So số đơn đang giao ghi trên từng nhân viên với số đơn thực tế
        (đơn chưa kết thúc đang gán cho nhân viên đó).
        Trả về danh sách (nhân viên, số đang ghi, số đúng). ap_dung=True thì sửa lại và lưu."""
        dem = {}
        for dh in self.__danh_sach_don_hang:
            nv = dh.nhan_vien_giao_hang
            if nv is not None and dh.trang_thai not in DonHang.TRANG_THAI_KET_THUC:
                dem[nv.ma_nhan_vien] = dem.get(nv.ma_nhan_vien, 0) + 1
        khac = []
        for nv in self.__danh_sach_nhan_vien:
            dung = dem.get(nv.ma_nhan_vien, 0)
            if nv.so_don_dang_giao != dung:
                khac.append((nv, nv.so_don_dang_giao, dung))
                if ap_dung:
                    nv.so_don_dang_giao = dung
        if ap_dung and khac:
            self.luu_du_lieu()
        return khac

    def loc_don_hang(self, ma_don_hang: str = "", ma_khach_hang: str = "", trang_thai: str = None, ngay_tao: date = None) -> list[DonHang]:
        if isinstance(ngay_tao, str) and ngay_tao.strip():
            try:
                ngay_tao = datetime.fromisoformat(ngay_tao).date()
            except ValueError:
                raise ValueError("[!] Lỗi : Chuỗi ngày tạo không đúng chuẩn định dạng ISO")
        elif isinstance(ngay_tao, datetime):
            ngay_tao = ngay_tao.date()

        if trang_thai is not None:
            try:
                trang_thai = TrangThai(trang_thai)
            except (ValueError, TypeError):
                raise ValueError("[!] Lỗi : trạng thái lọc không hợp lệ") 

        ma_don_hang = ma_don_hang.strip()
        ma_khach_hang = ma_khach_hang.strip()
        ketqua = []
        for dh in self.danh_sach_don_hang:
            if ma_don_hang and dh.ma_don_hang.lower() != ma_don_hang.lower():
                continue
            if ma_khach_hang and dh.khach_hang.ma_khach_hang.lower() != ma_khach_hang.lower():
                continue
            if trang_thai is not None and dh.trang_thai != trang_thai:
                continue
            if ngay_tao is not None and dh.ngay_tao.date() != ngay_tao:
                continue
            ketqua.append(dh)
        return ketqua

    def tim_don_hang_theo_ma(self, ma_don_hang: str) -> DonHang:
        ma = ma_don_hang.strip().lower()
        if not ma:
            raise ValueError("[!] Lỗi : mã đơn hàng muốn tìm kiếm không được để trống")

        for dh in self.__danh_sach_don_hang:
            if dh.ma_don_hang.lower() == ma:
                return dh
        raise ValueError(f"[!] Lỗi : không tìm thấy {ma_don_hang} trong danh sách đơn hàng")

    def xoa_don_hang(self, ma_don_hang: str) -> None:
        don_hang = self.tim_don_hang_theo_ma(ma_don_hang)
        if don_hang.trang_thai != TrangThai.DA_HUY:
            raise ValueError("[!] Lỗi : chỉ được xóa các đơn ở trạng thái đã hủy thôi")
        self.__danh_sach_don_hang.remove(don_hang)
        self.luu_du_lieu()

    def thong_ke_doanh_thu(self) -> dict:
        thong_ke = {}
        for dh in self.__danh_sach_don_hang:
            if dh.trang_thai != TrangThai.THANH_CONG:
                continue
            for ma, tien in dh.tinh_doanh_thu_theo_san_pham().items():
                thong_ke[ma] = thong_ke.get(ma, 0) + tien
        return thong_ke

    def thong_ke_ty_le_giao(self) -> float:
        if not self.__danh_sach_don_hang:
            return 0.0
        so_don_thanh_cong = sum(1 for dh in self.__danh_sach_don_hang if dh.trang_thai == TrangThai.THANH_CONG)
        so_don_hoan_tra = sum(1 for dh in self.__danh_sach_don_hang if dh.trang_thai == TrangThai.HOAN_TRA)

        mau_so = so_don_thanh_cong + so_don_hoan_tra
        return 0.0 if mau_so == 0 else (so_don_thanh_cong / mau_so * 100)