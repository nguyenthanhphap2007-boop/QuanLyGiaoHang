# model/entities.py
from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum
import re
from cau_hinh import (
    PHI_MOI_KG,
    PHI_MOI_KM,
    PHI_DE_VO,
    TY_LE_BAO_HIEM,
    TEN_DAC_TINH,
    dinh_dang_tien,
    dinh_dang_thoi_gian,
    la_mat_khau_hop_le,
    tao_hash_mat_khau
)

# ================= TRẠNG THÁI =================
class TrangThai(str, Enum):
    CHO_XAC_NHAN = "Chờ xác nhận"
    DA_XAC_NHAN  = "Đã xác nhận"
    DANG_GIAO    = "Đang giao"
    THANH_CONG   = "Giao thành công"
    HOAN_TRA     = "Hoàn trả"
    DA_HUY       = "Đã hủy"

CHUYEN_HOP_LE: dict[TrangThai, set[TrangThai]] = {
    TrangThai.CHO_XAC_NHAN: {TrangThai.DA_XAC_NHAN, TrangThai.DA_HUY},
    TrangThai.DA_XAC_NHAN:  {TrangThai.DANG_GIAO, TrangThai.DA_HUY},
    TrangThai.DANG_GIAO:    {TrangThai.THANH_CONG, TrangThai.HOAN_TRA},
    TrangThai.THANH_CONG:   set(),
    TrangThai.HOAN_TRA:     set(),
    TrangThai.DA_HUY:       set(),
}

# ================= KHÁCH HÀNG =================
class KhachHang:
    def __init__(self, ma_khach_hang: str, ten_khach_hang: str, so_dien_thoai: str, dia_chi: str):
        if not isinstance(ma_khach_hang, str) or not isinstance(so_dien_thoai, str):
            raise ValueError("[!] Lỗi : mã khách hàng và số điện thoại không được để trống (None)")
        
        pattern_ma = r"^KH\d{3,4}$"
        if not re.fullmatch(pattern_ma, ma_khach_hang.strip()):
            raise ValueError("[!] Lỗi : Mã khách hàng phải có định dạng KH kèm 3-4 chữ số (VD: KH001)")
        
        self.__ma_khach_hang = ma_khach_hang.strip()
        self.ten_khach_hang = ten_khach_hang  
        self.so_dien_thoai = so_dien_thoai
        self.dia_chi = dia_chi

    @property
    def ma_khach_hang(self) -> str:
        return self.__ma_khach_hang

    @property
    def ten_khach_hang(self) -> str:
        return self.__ten_khach_hang

    @ten_khach_hang.setter
    def ten_khach_hang(self, Ten_khach_hang: str):
        if Ten_khach_hang.strip():
            self.__ten_khach_hang = Ten_khach_hang.strip()
        else:
            raise ValueError("[!] Lỗi : Tên khách hàng không được để trống")

    @property
    def so_dien_thoai(self) -> str:
        return self.__so_dien_thoai

    @so_dien_thoai.setter
    def so_dien_thoai(self, So_dien_thoai: str):
        pattern = r"^0\d{9}$"
        if re.fullmatch(pattern, So_dien_thoai.strip()):
            self.__so_dien_thoai = So_dien_thoai.strip()
        else:
            raise ValueError("[!] Lỗi : Số điện thoại phải bắt đầu bằng số 0 và phải đủ 10 số")

    @property
    def dia_chi(self) -> str:
        return self.__dia_chi

    @dia_chi.setter
    def dia_chi(self, Dia_chi: str):
        if Dia_chi.strip():
            self.__dia_chi = Dia_chi
        else:
            raise ValueError("[!] Lỗi : Địa chỉ khách hàng không được để trống")

    def lay_thong_tin(self):
        return (f"Mã khách hàng      : {self.ma_khach_hang}\n"
                f"Tên khách hàng     : {self.ten_khach_hang}\n"
                f"Số điện thoại      : {self.so_dien_thoai}\n"
                f"Địa chỉ            : {self.dia_chi}\n")

    def to_dict(self):
        return {
            "ma_khach_hang": self.ma_khach_hang,
            "ten_khach_hang": self.ten_khach_hang,
            "so_dien_thoai": self.so_dien_thoai,
            "dia_chi": self.dia_chi
        }

    def xuat_thong_tin_khach_hang(self):
        return (
            f"Mã khách hàng  :{self.ma_khach_hang}\n"
            f"Tên khách hàng :{self.ten_khach_hang}\n"
            f"Số điện thoại  : {self.so_dien_thoai}\n"
            f"Địa chỉ        : {self.dia_chi}\n"
        )

# ================= ĐẶC TÍNH =================
class DacTinhGiaoHang(ABC):
    @abstractmethod
    def tinh_phu_phi(self, gia_ban: float, trong_luong: float) -> float:
        pass 

class DacTinhDeVo(DacTinhGiaoHang):
    def tinh_phu_phi(self, gia_ban, trong_luong: float) -> float:
        return PHI_DE_VO

class DacTinhGiaTriCao(DacTinhGiaoHang):
    def tinh_phu_phi(self, gia_ban: float, trong_luong: float) -> float:
        return gia_ban * TY_LE_BAO_HIEM

# ================= SẢN PHẨM =================
class SanPham:
    def __init__(self, ma_san_pham: str, ten_san_pham: str, gia_ban: float, trong_luong: float):
        if not ma_san_pham.strip():
            raise ValueError("[!] Lỗi : Mã sản phẩm không được để trống")
        self.__ma_san_pham = ma_san_pham.strip()
        self.__danh_sach_dac_tinh: list[DacTinhGiaoHang] = []
        self.ten_san_pham = ten_san_pham
        self.gia_ban = gia_ban
        self.trong_luong = trong_luong

    @property
    def ma_san_pham(self) -> str:
        return self.__ma_san_pham

    @property 
    def ten_san_pham(self) -> str:
        return self.__ten_san_pham

    @ten_san_pham.setter
    def ten_san_pham(self, Ten_san_pham: str):
        if Ten_san_pham.strip():
            self.__ten_san_pham = Ten_san_pham
        else:
            raise ValueError("[!] Lỗi : Tên sản phẩm không được để trống")

    @property
    def gia_ban(self) -> float:
        return self.__gia_ban

    @gia_ban.setter
    def gia_ban(self, Gia_ban: float):
        if not isinstance(Gia_ban, (int, float)) or isinstance(Gia_ban, bool):
            raise ValueError("[!] Lỗi : giá bán phải là kiểu số thực hoặc là kiểu số nguyên")
        if Gia_ban < 0:
            raise ValueError("[!] Lỗi : giá bán không được âm")
        self.__gia_ban = float(Gia_ban)

    @property
    def trong_luong(self) -> float:
        return self.__trong_luong

    @trong_luong.setter
    def trong_luong(self, Trong_luong: float):
        if not isinstance(Trong_luong, (int, float)) or isinstance(Trong_luong, bool) or Trong_luong <= 0:
            raise ValueError("[!] Lỗi : Trọng lượng phải là số lớn hơn 0")
        self.__trong_luong = Trong_luong
    
    @property 
    def danh_sach_dac_tinh(self):
        return list(self.__danh_sach_dac_tinh)

    def lay_gia(self):
        return f"Giá bán : {self.gia_ban:.1f} VND"

    def them_dac_tinh(self, dac_tinh: DacTinhGiaoHang):
        if not isinstance(dac_tinh, DacTinhGiaoHang):
            raise ValueError("[!] Lỗi : đối tượng không phải đặc tính giao hàng hợp lệ")
        self.__danh_sach_dac_tinh.append(dac_tinh)

    def tinh_phu_phi(self) -> float:
        return sum(dt.tinh_phu_phi(self.gia_ban, self.trong_luong) for dt in self.__danh_sach_dac_tinh)

    def dat_lai_dac_tinh(self, ds_dac_tinh: list[DacTinhGiaoHang]) -> None:
        for d in ds_dac_tinh:
            if not isinstance(d, DacTinhGiaoHang):
                raise ValueError("[!] Lỗi : danh sách chứa phần tử không phải đặc tính giao hàng")
        self.__danh_sach_dac_tinh = list(ds_dac_tinh)

    def to_dict(self):
        return {
            "ma_san_pham": self.ma_san_pham,
            "ten_san_pham": self.ten_san_pham,
            "gia_ban": self.gia_ban,
            "trong_luong": self.trong_luong,
            "dac_tinh": [type(dt).__name__ for dt in self.__danh_sach_dac_tinh]
        }

    def mo_ta_dac_tinh(self) -> str:
        ten = [TEN_DAC_TINH.get(type(dt).__name__, type(dt).__name__)
               for dt in self.__danh_sach_dac_tinh]
        return ", ".join(ten) if ten else "Không có"

    def xuat_thong_tin_san_pham(self):
        return (
            f"Mã sản phẩm : {self.ma_san_pham}\n"
            f"Tên sản phẩm : {self.ten_san_pham}\n"
            f"Giá bán : {dinh_dang_tien(self.gia_ban)}\n"
            f"Trọng lượng : {self.trong_luong} kg\n"
            f"Đặc tính : {self.mo_ta_dac_tinh()}\n"
        )

# ================= NHÂN VIÊN GIAO HÀNG =================
class NhanVienGiaoHang:
    def __init__(self, ma_nhan_vien: str, ten_nhan_vien: str, so_don_dang_giao: int, gioi_han_don_hang: int):
        if not ma_nhan_vien.strip():
            raise ValueError("[!] Lỗi : Mã nhân viên không được để trống")
        self.__ma_nhan_vien = ma_nhan_vien.strip()
        self.ten_nhan_vien = ten_nhan_vien
        self.so_don_dang_giao = so_don_dang_giao
        self.gioi_han_don_hang = gioi_han_don_hang

    @property 
    def ma_nhan_vien(self) -> str:
        return self.__ma_nhan_vien

    @property
    def ten_nhan_vien(self) -> str:
        return self.__ten_nhan_vien

    @ten_nhan_vien.setter
    def ten_nhan_vien(self, Ten_nhan_vien):
        if Ten_nhan_vien.strip():
            self.__ten_nhan_vien = Ten_nhan_vien
        else:
            raise ValueError("[!] Lỗi : Tên nhân viên không được để trống")

    @property
    def so_don_dang_giao(self) -> int:
        return self.__so_don_dang_giao

    @so_don_dang_giao.setter
    def so_don_dang_giao(self, So_don_dang_giao: int):
        if (not isinstance(So_don_dang_giao, int) or isinstance(So_don_dang_giao, bool) or So_don_dang_giao < 0):
            raise ValueError("[!] Lỗi : Số đơn đang giao phải là số nguyên không âm")
        self.__so_don_dang_giao = So_don_dang_giao

    @property
    def gioi_han_don_hang(self) -> int:
        return self.__gioi_han_don_hang

    @gioi_han_don_hang.setter
    def gioi_han_don_hang(self, Gioi_han_don_hang: int):
        if (not isinstance(Gioi_han_don_hang, int) or isinstance(Gioi_han_don_hang, bool) or Gioi_han_don_hang <= 0):
            raise ValueError("[!] Lỗi : Giới hạn đơn hàng phải là số nguyên lớn hơn 0")
        self.__gioi_han_don_hang = Gioi_han_don_hang

    def kiem_tra_san_sang(self) -> bool:
        return self.so_don_dang_giao < self.gioi_han_don_hang

    def nhan_don_hang(self, ma_don_hang: str) -> str:
        if not self.kiem_tra_san_sang():
            raise ValueError(f"Nhân viên {self.ten_nhan_vien} đã đủ {self.gioi_han_don_hang} đơn hàng")
        self.so_don_dang_giao += 1
        return f"[->] Nhận đơn hàng có mã {ma_don_hang} thành công"
     
    def giai_phong_don(self) -> None:
        if self.so_don_dang_giao > 0:
            self.so_don_dang_giao -= 1

    def to_dict(self):
        return {
            "ma_nhan_vien": self.ma_nhan_vien,
            "ten_nhan_vien": self.ten_nhan_vien,
            "so_don_dang_giao": self.so_don_dang_giao,
            "gioi_han_don_hang": self.gioi_han_don_hang
        }

    def xuat_thong_tin_nhan_vien(self):
        return (
            f"Mã nhân viên       : {self.ma_nhan_vien}\n"
            f"Tên nhân viên      : {self.ten_nhan_vien}\n"
            f"Số đơn đang giao   : {self.so_don_dang_giao}\n"
            f"Giới hạn đơn hàng  : {self.gioi_han_don_hang}\n"
        )

# ================= CHI TIẾT ĐƠN HÀNG =================
class ChiTietDonHang:
    def __init__(self, san_pham: SanPham, so_luong: int, don_gia: float = None, trong_luong: float = None, phu_phi_don_vi: float = None):
        if not isinstance(san_pham, SanPham):
            raise ValueError("[!] Lỗi : không phải là sản phẩm ")
        self.__san_pham = san_pham
        if (not isinstance(so_luong, int) or isinstance(so_luong, bool) or so_luong <= 0):
            raise ValueError("[!] Lỗi : số lượng phải lớn hơn 0")
        self.__so_luong = so_luong
        if don_gia is None:
            don_gia = san_pham.gia_ban
        elif (not isinstance(don_gia, (int, float)) or don_gia <= 0):
            raise ValueError("[!] Lỗi : đơn giá bắt buộc phải lớn hơn 0")
        self.__don_gia = don_gia
        self.__trong_luong = san_pham.trong_luong if trong_luong is None else trong_luong
        self.__phu_phi_don_vi = san_pham.tinh_phu_phi() if phu_phi_don_vi is None else phu_phi_don_vi

    @property 
    def san_pham(self):
        return self.__san_pham

    @property 
    def so_luong(self):
        return self.__so_luong

    @property 
    def don_gia(self):
        return self.__don_gia

    @property 
    def trong_luong(self):
        return self.__trong_luong

    @property 
    def phu_phi_don_vi(self):
        return self.__phu_phi_don_vi

    def thanh_tien(self) -> float:
        return round(self.__don_gia * self.__so_luong)

    def xuat_thong_tin_chi_tiet_don_hang(self) -> str:
        return (
            f"    - {self.san_pham.ma_san_pham} | {self.san_pham.ten_san_pham}\n"
            f"      Số lượng    : {self.so_luong}\n"
            f"      Đơn giá     : {dinh_dang_tien(self.don_gia)}\n"
            f"      Thành tiền  : {dinh_dang_tien(self.thanh_tien())}\n"
            f"      Trọng lượng : {self.trong_luong} kg\n"
            f"      Đặc tính    : {self.san_pham.mo_ta_dac_tinh()}\n"
        )

# ================= ĐƠN HÀNG =================
class DonHang:
    TRANG_THAI_KET_THUC = {TrangThai.THANH_CONG, TrangThai.HOAN_TRA, TrangThai.DA_HUY}

    def __init__(self, ma_don_hang: str, khach_hang: KhachHang, khoang_cach: float,
                 danh_sach_san_pham: list[ChiTietDonHang],
                 trang_thai: str = TrangThai.CHO_XAC_NHAN, ngay_tao: datetime = None, lich_su = None):
        if not ma_don_hang.strip():
            raise ValueError("[!] Lỗi : Mã đơn hàng không được để trống")
        if not isinstance(khach_hang, KhachHang):
            raise ValueError("[!] Lỗi : Đơn hàng phải gắn với một khách hàng hợp lệ")
        
        self.__ma_don_hang = ma_don_hang.strip()
        self.__khach_hang = khach_hang
        self.__danh_sach_san_pham = list(danh_sach_san_pham)
        self.__trang_thai = TrangThai(trang_thai)
        
        if not isinstance(khoang_cach, (int, float)) or khoang_cach < 0:
            raise ValueError("[!] Lỗi : Khoảng cách giao hàng không được âm")
        self.__khoang_cach = khoang_cach
        
        if ngay_tao is None:
            self.__ngay_tao = datetime.now()
        elif isinstance(ngay_tao, str):
            self.__ngay_tao = datetime.fromisoformat(ngay_tao)
        else:
            self.__ngay_tao = ngay_tao

        if lich_su is None: 
            self.__lich_su_cap_nhat = [(self.__ngay_tao, self.__trang_thai)]
        else:
            self.__lich_su_cap_nhat = [(datetime.fromisoformat(t), TrangThai(s)) for t, s in lich_su]
        self.__nhan_vien_giao_hang = None

    @property 
    def ma_don_hang(self) -> str:
        return self.__ma_don_hang

    @property 
    def khach_hang(self):
        return self.__khach_hang

    @property 
    def danh_sach_san_pham(self) -> list:
        return list(self.__danh_sach_san_pham)

    @property 
    def nhan_vien_giao_hang(self):
        return self.__nhan_vien_giao_hang

    @property 
    def trang_thai(self):
        return self.__trang_thai

    @property 
    def lich_su_cap_nhat(self):
        return list(self.__lich_su_cap_nhat)

    @property 
    def ngay_tao(self):
        return self.__ngay_tao

    @property 
    def khoang_cach(self):
        return self.__khoang_cach
    @khoang_cach.setter 
    def khoang_cach(self,kc):
        if kc <= 0:
            raise ValueError("[!] Lỗi : khoảng cách phải lớn hơn 0")
        self.__khoang_cach = kc 

    def khoi_phuc_nhan_vien(self, nhan_vien: NhanVienGiaoHang):
        if not isinstance(nhan_vien, NhanVienGiaoHang):
            raise ValueError("[!] Lỗi : không phải nhân viên")
        self.__nhan_vien_giao_hang = nhan_vien

    def them_chi_tiet_don_hang(self, chi_tiet_don_hang: ChiTietDonHang) -> str:
        if not isinstance(chi_tiet_don_hang, ChiTietDonHang):
            raise ValueError("[!] Lỗi : không phải đối tượng chi tiết đơn hàng")
        if self.__trang_thai != TrangThai.CHO_XAC_NHAN:
            raise ValueError("[!] Lỗi : chỉ được thêm xác sản phẩm chờ xác nhận")
        self.__danh_sach_san_pham.append(chi_tiet_don_hang)
        return f"[->] Thêm {chi_tiet_don_hang.san_pham.ma_san_pham} vào danh sách sản phẩm thành công"

    def cap_nhat_trang_thai(self, trang_thai_moi):
        try:
            trang_thai_moi = TrangThai(trang_thai_moi)
        except ValueError:
            raise ValueError(f"[!] Lỗi : trạng thái '{trang_thai_moi}'không tồn tại")
        if trang_thai_moi not in CHUYEN_HOP_LE[self.__trang_thai]:
            raise ValueError(f"[!] Lỗi :Không thể chuyển từ '{self.__trang_thai.value}' sang '{trang_thai_moi.value}'")
        if trang_thai_moi == TrangThai.DA_XAC_NHAN and not self.__danh_sach_san_pham:
            raise ValueError("[!] Lỗi : đơn hàng chưa có sản phẩm nên không thể xác nhận được")
        if trang_thai_moi == TrangThai.DANG_GIAO and self.__nhan_vien_giao_hang is None:
            raise ValueError("[!] Lỗi : chưa phân công nhân viên giao hàng, không thể giao được")
        

        self.__trang_thai = trang_thai_moi
        self.__lich_su_cap_nhat.append((datetime.now(), trang_thai_moi))
        if trang_thai_moi in self.TRANG_THAI_KET_THUC and self.nhan_vien_giao_hang is not None:
            self.__nhan_vien_giao_hang.giai_phong_don()

    def tinh_tong_tien_va_phi(self):
        tong_tien = sum(ct.thanh_tien() for ct in self.__danh_sach_san_pham)
        tong_kg = sum(ct.trong_luong * ct.so_luong for ct in self.__danh_sach_san_pham)
        tong_phu_phi = sum(ct.phu_phi_don_vi * ct.so_luong for ct in self.__danh_sach_san_pham)
        tong_phi = tong_kg * PHI_MOI_KG + self.__khoang_cach * PHI_MOI_KM + tong_phu_phi
        return round(tong_tien, 2), round(tong_phi, 2)

    def phan_cong_nhan_vien(self, nhan_vien: NhanVienGiaoHang):
        if not isinstance(nhan_vien, NhanVienGiaoHang):
            raise ValueError("[!] Lỗi : Không phải là nhân viên giao hàng")
        if self.__trang_thai in self.TRANG_THAI_KET_THUC:
            raise ValueError("[!] Lỗi : Đơn đã kết thúc , không thể phân công")
        if nhan_vien is self.nhan_vien_giao_hang:
            return

        nhan_vien.nhan_don_hang(self.ma_don_hang)
        if self.__nhan_vien_giao_hang is not None:
            self.__nhan_vien_giao_hang.giai_phong_don()
        self.__nhan_vien_giao_hang = nhan_vien

    def tinh_doanh_thu_theo_san_pham(self) -> dict[str, float]:
        ket_qua = {}
        for chitiet in self.__danh_sach_san_pham:
            ma = chitiet.san_pham.ma_san_pham
            ket_qua[ma] = ket_qua.get(ma, 0) + chitiet.thanh_tien()
        return ket_qua

    def to_dict(self):
        return {
            "ma_don_hang": self.ma_don_hang,
            "ma_khach_hang": self.khach_hang.ma_khach_hang,
            "khoang_cach": self.__khoang_cach,
            "danh_sach_san_pham": [{"ma_san_pham": ct.san_pham.ma_san_pham, "so_luong": ct.so_luong, "don_gia": ct.don_gia, "trong_luong": ct.trong_luong, "phu_phi": ct.phu_phi_don_vi} for ct in self.__danh_sach_san_pham],
            "ma_nhan_vien": self.nhan_vien_giao_hang.ma_nhan_vien if self.nhan_vien_giao_hang else None,
            "trang_thai": self.trang_thai.value,
            "ngay_tao": self.ngay_tao.isoformat(),
            "lich_su": [[t.isoformat(), s.value] for t, s in self.__lich_su_cap_nhat]
        }

    def xuat_thong_tin_don_hang(self):
        nv = self.nhan_vien_giao_hang
        nhan_vien = "Chưa phân công" if nv is None else f"{nv.ma_nhan_vien} - {nv.ten_nhan_vien}"

        if self.danh_sach_san_pham:
            danh_sach = "\n".join(
                ct.xuat_thong_tin_chi_tiet_don_hang()
                for ct in self.danh_sach_san_pham
            )
        else:
            danh_sach = "Chưa có sản phẩm"

        lich_su = "".join(f"    {dinh_dang_thoi_gian(t)}  →  {s.value}\n"
                         for t, s in self.__lich_su_cap_nhat)

        tong_tien, tong_phi = self.tinh_tong_tien_va_phi()

        return (
            f"Mã đơn hàng    : {self.ma_don_hang}\n"
            f"Khách hàng     : {self.khach_hang.ma_khach_hang} - {self.khach_hang.ten_khach_hang}\n"
            f"Khoảng cách    : {self.khoang_cach} km\n"
            f"Nhân viên giao : {nhan_vien}\n"
            f"Trạng thái     : {self.trang_thai.value}\n"
            f"Ngày tạo       : {dinh_dang_thoi_gian(self.ngay_tao)}\n"
            f"\n"
            f"  Sản phẩm:\n"
            f"{danh_sach}"
            f"\n"
            f"  Tiền hàng      : {dinh_dang_tien(tong_tien)}\n"
            f"  Phí giao hàng  : {dinh_dang_tien(tong_phi)}\n"
            f"\n"
            f"  Lịch sử cập nhật:\n"
            f"{lich_su}"
        )

#=========================== TÀI KHOẢN ===========================
class QuyenTruyCap(str,Enum):
    ADMIN = "Quản trị viên"
    NHAN_VIEN = "Nhân viên"

class TaiKhoan:
    def __init__(self,ten_dang_nhap:str,mat_khau:str,quyen_truy_cap : str = QuyenTruyCap.NHAN_VIEN,da_bam:bool = False):
        if not isinstance(ten_dang_nhap,str) or isinstance(ten_dang_nhap,bool) or not ten_dang_nhap.strip():
            raise ValueError("[!] Lỗi : tên tài khoảng phải là một chuỗi và không được để trống")
        if not isinstance(mat_khau,str) or isinstance(mat_khau,bool) :
            raise ValueError("[!] Lỗi : mật khẩu tài khoản là một chuỗi")
        self.__ten_dang_nhap = ten_dang_nhap.strip()
        if da_bam == True:
            self.__mat_khau_hash = mat_khau.strip()
        else : 
            if not la_mat_khau_hop_le(mat_khau):
                raise ValueError("[!] Lỗi : mật khẩu tài khoản không hợp lệ")
            self.mat_khau_hash = mat_khau.strip()
        self.__quyen_truy_cap = QuyenTruyCap(quyen_truy_cap)

    # property cho tên đăng nhập tài khoản
    @property
    def ten_dang_nhap(self):
        return self.__ten_dang_nhap

    #property cho mật khẩu
    @property
    def mat_khau_hash(self):
        return self.__mat_khau_hash
    @mat_khau_hash.setter 
    def mat_khau_hash(self,mat_khau_moi:str):
        if la_mat_khau_hop_le(mat_khau_moi):
            self.__mat_khau_hash = tao_hash_mat_khau(mat_khau_moi)


    #property cho quyền truy cập
    @property
    def quyen_truy_cap(self):
        return self.__quyen_truy_cap

    def to_dict(self):
        return {
            "ten_dang_nhap" : self.__ten_dang_nhap,
            "mat_khau_hash" : self.__mat_khau_hash,
            "quyen_truy_cap":self.__quyen_truy_cap.value
        }

    def xuat_thong_tin_tai_khoan(self):
        return (
            f"Tên đăng nhập : {self.ten_dang_nhap}\n"
            f"Mật khẩu : ********\n"
            f"Quyền truy cập : {self.quyen_truy_cap.value}\n"
        )

    

        