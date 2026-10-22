"""
các hàm bổ trợ cho chương trình
"""
def ChuanHoaTen(ten_khach_hang:str)->str:
    danh_sach_tu = ten_khach_hang.split() # dung de tach cac tu 

    danh_sach_moi=[] # tao mot danh sach chua cac tu chuan hoa

    for tu in danh_sach_tu:
        tu_chuan_hoa= tu.capitalize() # chuan hoa cac tu
        danh_sach_moi.append(tu_chuan_hoa)

    ket_qua = ' '.join(danh_sach_moi) # chuoi moi sau khi chuan hoa ghep lai voi nhau qua ' '

    return ket_qua;

def is_valid_name_isalpha(name: str) -> bool:
    name_clean = name.strip()
    if not name_clean:
        return False  # Chuỗi rỗng hoặc chỉ có khoảng trắng
    
    # Loại bỏ tất cả khoảng trắng, kiểm tra phần còn lại
    name_without_spaces = name_clean.replace(" ", "")
    
    return name_without_spaces.isalpha()
# ham nhap ho ten bo tro cho bai 1
def NhapMotChuoi()->str:
    while True:
        try :
            string = input("Nhap ho ten :").strip()
            if is_valid_name_isalpha(string):
                return string
            print("Vui long nhap ten la chuoi!!!")
        except ValueError:
            print("Nhap ten khong hop le !!!!")

"""
Các hằng số
"""
PHI_MOI_KG   = 5_000
PHI_MOI_KM   = 2_000
PHI_DE_VO    = 25_000
TY_LE_BAO_HIEM = 0.05





"""
Các thư viện 
"""
from abc import ABC, abstractmethod
from datetime import datetime,date,timedelta
from enum import Enum
import re
import json
import os
import random

"""
Dữ liệu chính
"""

HO_LIST = ["Nguyễn","Lê","Trần","Phạm","Lý","Hoàng","Huỳnh","Phan","Vũ","Võ"]
TEN_DEM_LIST = ["Ái","An","Bảo","Hải","Linh","Khánh","Như","Nhã","Minh","Phương","Ngọc","Vân","Thảo","Nhã","Đức","Hữu","Quang","Thiện","Nguyên","Phong","Tuấn","Duy","Hoàng"]
TEN_LIST = ["Anh","Bách","Chiến","Dũng","Khánh","Hải","Khôi","Long","Văn","Nam","Tuấn","Toàn","Ngữ","Pháp","Hòa","Quân","Phúc","Đức","Hiền","Kiên","Kiệt"]
DIA_CHI_LIST = ["Hà Nội","Hồ Chí Minh","Đà Nẵng","Cần Thơ","Khánh Hòa","Vũng Tàu","Cà Mau","Hải Phòng","Đồng Nai","Bình"
"Dương","Quảng Trị","Sơn La","Tây Ninh","Thái Nguyên","Thanh Hóa","Tuyên Quang"]
SAN_PHAM_NAME_LIST = ["Laptop", "Điện thoại", "Tivi", "Bàn phím", "Chuột", "Tai nghe", "Balo", "Sách", "Đồng hồ", "Giày"]

# hàm tạo tên khách hàng ngẫu nhiên
def tao_ten_ngau_nhien():
    return f"{random.choice(HO_LIST)} {random.choice(TEN_DEM_LIST)} {random.choice(TEN_LIST)}"

# hàm tạo số điện thoại ngẫu nhiên
def tao_sdt_ngau_nhien():
    return f"09{random.randint(10000000,99999999)}"

# hàm tạo khách hàng ngẫu nhiên
def tao_khach_hang_ngau_nhien(so_luong = 50):
    ds = []
    for i in range(1,so_luong+1):
        ds.append({"ma_khach_hang":f"KH{i:03d}",
                   "ten_khach_hang":tao_ten_ngau_nhien(),
                   "so_dien_thoai" :tao_sdt_ngau_nhien(),
                   "dia_chi":random.choice(DIA_CHI_LIST)
                   })
    return ds

# hàm tạo sản phầm ngẫu nhiên
def tao_san_pham_ngau_nhien(so_luong=50):
    ds = []
    for i in range(1,so_luong+1):
        dac_tinh = []
        if random.random() > 0.7: dac_tinh.append("DacTinhDeVo")
        if random.random() > 0.8: dac_tinh.append("DacTinhGiaTriCao")
        ds.append({
            "ma_san_pham" : f"SP{i:02d}",
            "ten_san_pham" : f"{random.choice(SAN_PHAM_NAME_LIST)} Model {random.randint(100,999)}",
            "gia_ban" : float(random.choice([150000, 500000, 1200000, 4500000, 15000000, 25000000])),
            "trong_luong" : round(random.uniform(0.2,0.5),1),
            "dac_tinh":dac_tinh 
        })
    return ds

# hàm tạo nhân viên ngẫu nhiên
def tao_nhan_vien_ngau_nhien(so_luong =15):
    ds = []
    for i in range(1,so_luong+1):
        ds.append({
            "ma_nhan_vien" : f"NV{i:02d}",
            "ten_nhan_vien":tao_ten_ngau_nhien(),
            "so_don_dang_giao":random.randint(0,3),
            "gioi_han_don_hang":random.randint(4,8)
        })
    return ds

# hàm tạo đơn hàng ngẫu nhiên
def tao_don_hang_ngau_nhien(so_luong=50,ds_kh=None,ds_sp=None,ds_nv=None):
    ds = []
    trang_thai_list = ["Chờ xác nhận", "Đã xác nhận", "Đang giao", "Giao thành công", "Đã hủy", "Hoàn trả"]
    
    for i in range(1,so_luong+1):
        ngay_tao = datetime.now() - timedelta(days=random.randint(1, 30), hours=random.randint(1, 12))
        lich_su = [[ngay_tao.isoformat(timespec='seconds'), "Chờ xác nhận"]]
        thoi_gian_hien_tai = ngay_tao
        tt_hien_tai = random.choice(trang_thai_list)
        if tt_hien_tai != "Chờ xác nhận":
            thoi_gian_hien_tai += timedelta(hours=random.randint(1, 5))
            lich_su.append([thoi_gian_hien_tai.isoformat(timespec='seconds'), "Đã xác nhận" if tt_hien_tai != "Đã hủy" else "Đã hủy"])
            
            if tt_hien_tai in ["Đang giao", "Giao thành công", "Hoàn trả"]:
                thoi_gian_hien_tai += timedelta(hours=random.randint(1, 5))
                lich_su.append([thoi_gian_hien_tai.isoformat(timespec='seconds'), "Đang giao"])
                
                if tt_hien_tai in ["Giao thành công", "Hoàn trả"]:
                   thoi_gian_hien_tai += timedelta(days=random.randint(1, 3),hours=random.randint(1, 12), minutes=random.randint(1, 59))
                   lich_su.append([thoi_gian_hien_tai.isoformat(timespec='seconds'), tt_hien_tai])

        # xử lý logic nhân viên
        # chỉ có nhân viên khi đang hoặc đã hoàn tất đơn hàng đang giao thôi
        ma_nv = None
        if tt_hien_tai in ["Đang giao", "Giao thành công", "Hoàn trả"]:
            ma_nv = random.choice(ds_nv)["ma_nhan_vien"]

        danh_sach_san_pham_don = []
        for _ in range(random.randint(1, 3)):
            sp = random.choice(ds_sp)
            danh_sach_san_pham_don.append({
                "ma_san_pham": sp["ma_san_pham"],
                "so_luong": random.randint(1, 5),
                "don_gia": sp["gia_ban"],
                "trong_luong": sp["trong_luong"],
                "phu_phi": 25000.0 if "DacTinhDeVo" in sp["dac_tinh"] else 0.0 # Sinh mẫu phụ phí cơ bản
            })

        ds.append({
            "ma_don_hang": f"DH{i:03d}",
            "ma_khach_hang": random.choice(ds_kh)["ma_khach_hang"],
            "khoang_cach": round(random.uniform(1.0, 30.0), 1),
            "danh_sach_san_pham": danh_sach_san_pham_don,
            "ma_nhan_vien": ma_nv,
            "trang_thai": tt_hien_tai,
            "ngay_tao": ngay_tao.isoformat(timespec='seconds'),
            "lich_su": lich_su
        })
    return ds

def tao_du_lieu_mau(thu_muc="data_mau"):
    os.makedirs(thu_muc, exist_ok=True)
    kh_data_sample = tao_khach_hang_ngau_nhien(50)
    nv_data_sample = tao_nhan_vien_ngau_nhien(15)
    sp_data_sample = tao_san_pham_ngau_nhien(50)
    dh_data_sample = tao_don_hang_ngau_nhien(50, kh_data_sample, sp_data_sample, nv_data_sample)

    # Lưu thẳng vào thư mục mới, giữ nguyên tên file chuẩn để class đọc được
    with open(f"{thu_muc}/khach_hang.json", "w", encoding="utf-8") as f:
        json.dump(kh_data_sample, f, ensure_ascii=False, indent=4)
    with open(f"{thu_muc}/san_pham.json", "w", encoding="utf-8") as f:
        json.dump(sp_data_sample, f, ensure_ascii=False, indent=4)
    with open(f"{thu_muc}/nhan_vien.json", "w", encoding="utf-8") as f:
        json.dump(nv_data_sample, f, ensure_ascii=False, indent=4)
    with open(f"{thu_muc}/don_hang.json", "w", encoding="utf-8") as f:
        json.dump(dh_data_sample, f, ensure_ascii=False, indent=4)




# bảng đổi tên đặc tính sang tiếng Việt khi in ra
TEN_DAC_TINH = {
    "DacTinhDeVo": "Dễ vỡ",
    "DacTinhGiaTriCao": "Giá trị cao",
}

def dinh_dang_tien(so_tien: float) -> str:
    return f"{so_tien:,.0f} đ"          # 350000.0 -> 350,000 đ

def dinh_dang_thoi_gian(thoi_gian) -> str:
    return thoi_gian.strftime("%d/%m/%Y %H:%M")   # 2026-10-18T08:30:00 -> 18/10/2026 08:30

# lớp đọc dữ liệu từ file json
class DuLieu:
    @staticmethod
    def doc_file_json(filename_input, du_lieu_mac_dinh=None):
        try:
            with open(filename_input, "r", encoding="utf-8") as file:
                noi_dung = file.read()
        except FileNotFoundError:
            if du_lieu_mac_dinh is not None:
                return du_lieu_mac_dinh                      # file chưa có -> bắt đầu rỗng
            raise FileNotFoundError(f"[!] Lỗi : không tìm thấy file '{filename_input}'") from None
        except PermissionError:
            raise PermissionError(f"[!] Lỗi : không có quyền đọc file '{filename_input}'") from None
        except UnicodeDecodeError:
            raise ValueError(f"[!] Lỗi : file '{filename_input}' không phải mã hóa UTF-8") from None
        if not noi_dung.strip():                             # rỗng = bất thường, KHÔNG coi là "chưa có dữ liệu"
            raise ValueError(f"[!] Lỗi : file '{filename_input}' bị rỗng, hãy khôi phục từ bản sao lưu")
        try:
            return json.loads(noi_dung)
        except json.JSONDecodeError as e:
            raise ValueError(f"[!] Lỗi : file '{filename_input}' sai JSON (dòng {e.lineno}, cột {e.colno})") from e

    @staticmethod
    def ghi_file_json(du_lieu, filename_out):
        tam = filename_out + ".tmp"
        try:
            with open(tam, "w", encoding="utf-8") as out:
                json.dump(du_lieu, out, ensure_ascii=False, indent=4)
            os.replace(tam, filename_out)                    # file thật luôn nguyên vẹn
        except OSError as ex:
            raise OSError(f"[!] Lỗi : lỗi hệ thống khi ghi '{filename_out}': {ex}") from ex

# Lớp khách hàng
class KhachHang:
    # hàm khởi tạo 
    def __init__(self, ma_khach_hang:str, ten_khach_hang:str,so_dien_thoai:str,dia_chi:str):

        if not isinstance(ma_khach_hang,str) or not isinstance(so_dien_thoai,str):
            raise ValueError("[!]  Lỗi : mã khách hàng và số điện thoại không được để trống (None)")
        # gán dữ liệu trực tiếp , không để người dùng gán trực tiếp vì đây là thuộc tính duy nhất và không thay đổi
        pattern_ma = r"^KH\d{3,4}$"
        if not re.match(pattern_ma, ma_khach_hang.strip()):
              raise ValueError("[!] Lỗi : Mã khách hàng phải có định dạng KH kèm 3-4 chữ số (VD: KH001)")
        self.__ma_khach_hang = ma_khach_hang.strip()

        # -> gọi setter để kiểm tra dữ liệu rồi mới gán
        self.ten_khach_hang = ten_khach_hang  
        self.so_dien_thoai = so_dien_thoai
        self.dia_chi = dia_chi
    # property cho thuộc tính mã khách hàng 
    @property
    def ma_khach_hang(self)->str:
        return self.__ma_khach_hang

    # property cho thuộc tính tên khách hàng
    @property
    def ten_khach_hang(self)->str:
        return self.__ten_khach_hang
    @ten_khach_hang.setter
    def ten_khach_hang(self,Ten_khach_hang:str):
        if Ten_khach_hang.strip() :
            self.__ten_khach_hang = Ten_khach_hang.strip()
        else:
            raise ValueError("[!] Lỗi : Tên khách hàng không được để trống")

    # property cho thuộc tính số điện thoại
    @property
    def so_dien_thoai(self)->str:
        return self.__so_dien_thoai
    @so_dien_thoai.setter
    def so_dien_thoai(self,So_dien_thoai:str):
        pattern = r"^0\d{9}$"
        if re.fullmatch(pattern, So_dien_thoai.strip()):
            self.__so_dien_thoai = So_dien_thoai.strip()
        else:
            raise ValueError("[!] Lỗi : Số điện thoại phải bắt đầu bằng số 0 và phải đủ 10 số")

    #property cho thuộc tính địa chỉ
    @property
    def dia_chi(self)->str:
        return self.__dia_chi
    @dia_chi.setter
    def dia_chi(self,Dia_chi:str):
        if Dia_chi.strip():
            self.__dia_chi = Dia_chi
        else:
            raise ValueError("[!] Lỗi : Địa chỉ khách hàng không được để trống")

    # phương thức lấy thông tin của một khách hàng
    def lay_thong_tin(self):
        return (f"Mã khách hàng      : {self.ma_khach_hang}\n"
                f"Tên khách hàng     : {self.ten_khach_hang}\n"
                f"Số điện thoại      : {self.so_dien_thoai}\n"
                f"Địa chỉ            : {self.dia_chi}\n")

    # phương thức chuyển đối tượng sang dict để đọc file json
    def to_dict(self):
        return {
            "ma_khach_hang":self.ma_khach_hang,
            "ten_khach_hang":self.ten_khach_hang,
            "so_dien_thoai":self.so_dien_thoai,
            "dia_chi":self.dia_chi
            }
    #phương thức xuất thông tin khách hàng
    def xuat_thong_tin_khach_hang(self):
        return (
            f"Mã khách hàng  :{self.ma_khach_hang}\n"
            f"Tên khách hàng :{self.ten_khach_hang}\n"
            f"Số điện thoại  : {self.so_dien_thoai}\n"
            f"Địa chỉ        : {self.dia_chi}\n"
            )

class DacTinhGiaoHang(ABC):
    @abstractmethod
    def tinh_phu_phi(self,gia_ban:float,trong_luong:float)->float:
        pass 

class DacTinhDeVo(DacTinhGiaoHang):
    def tinh_phu_phi(self, gia_ban, trong_luong:float)->float:
       return PHI_DE_VO

class DacTinhGiaTriCao(DacTinhGiaoHang):
    def tinh_phu_phi(self,gia_ban:float,trong_luong:float)->float:
        return gia_ban*TY_LE_BAO_HIEM # phí bảo hiểm là 5%

# lớp Sản phẩm
class SanPham:
    # phương thức khởi tạo sản phẩm
    def __init__(self,ma_san_pham:str,ten_san_pham:str,gia_ban:float,trong_luong:float):
        
        # gán dữ liệu trực tiếp , không để người dùng gán trực tiếp vì đây là thuộc tính duy nhất và không thay đổi
        if not ma_san_pham.strip() :
            raise ValueError("[!] Lỗi : Mã sản phẩm không được để trống")
        self.__ma_san_pham = ma_san_pham.strip()
        self.__danh_sach_dac_tinh : list[DacTinhGiaoHang] = []
        # -> gọi qua setter để kiểm tra dữ liệu rồi mới gán
        self.ten_san_pham = ten_san_pham
        self.gia_ban = gia_ban
        self.trong_luong = trong_luong

    # property cho mã sản phẩm
    @property
    def ma_san_pham(self)->str:
        return self.__ma_san_pham

    #property cho tên sản phẩm
    @property 
    def ten_san_pham(self)->str:
        return self.__ten_san_pham
    @ten_san_pham.setter
    def ten_san_pham(self,Ten_san_pham:str):
        if Ten_san_pham.strip():
            self.__ten_san_pham = Ten_san_pham
        else:
            raise ValueError("[!] Lỗi : Tên sản phẩm không được để trống")

    # property cho giá bán
    @property
    def gia_ban(self)->float:
        return self.__gia_ban
    @gia_ban.setter
    def gia_ban(self, Gia_ban: float):
        if not isinstance(Gia_ban, (int, float)) or isinstance(Gia_ban,bool):
           raise ValueError("[!] Lỗi : giá bán phải là kiểu số thực hoặc là kiểu số nguyên")
        if Gia_ban < 0:
           raise ValueError("[!] Lỗi : giá bán không được âm")
        self.__gia_ban = float(Gia_ban)            
        
        

    # property cho trọng lượng
    @property
    def trong_luong(self)->float:
        return self.__trong_luong
    @trong_luong.setter
    def trong_luong(self,Trong_luong:float):
        if not isinstance(Trong_luong,(int,float)) or isinstance(Trong_luong,bool) or Trong_luong <= 0:
            raise ValueError("[!] Lỗi : Trọng lượng phải là số lớn hơn 0")
        self.__trong_luong = Trong_luong
    
    @property 
    def danh_sach_dac_tinh(self):
        return list(self.__danh_sach_dac_tinh)


    # hàm lấy lấy giá 
    def lay_gia(self):
        return f"Giá bán : {self.gia_ban:.1f} VND"

    # phương thức thêm đặc tính 
    def them_dac_tinh(self,dac_tinh:DacTinhGiaoHang):
        if not isinstance(dac_tinh,DacTinhGiaoHang):
            raise ValueError("[!] Lỗi : đối tượng không phải đặc tính giao hàng hợp lệ")
        self.__danh_sach_dac_tinh.append(dac_tinh)

    
    # phương thức tính phụ phí
    def tinh_phu_phi(self) ->float:
        return sum(dt.tinh_phu_phi(self.gia_ban,self.trong_luong) for dt in self.__danh_sach_dac_tinh)

    # phương thức đặt lại đặc tính
    def dat_lai_dac_tinh(self,ds_dac_tinh: list[DacTinhGiaoHang])->None:
        for d in ds_dac_tinh:
           if not isinstance(d, DacTinhGiaoHang):
              raise ValueError("[!] Lỗi : danh sách chứa phần tử không phải đặc tính giao hàng")
        self.__danh_sach_dac_tinh = list(ds_dac_tinh)

    # phương thức chuyển đối tượng sang dict để đọc file json
    def to_dict(self):
        return {
            "ma_san_pham":self.ma_san_pham,
            "ten_san_pham":self.ten_san_pham,
            "gia_ban":self.gia_ban,
            "trong_luong":self.trong_luong,
            "dac_tinh":self.mo_ta_dac_tinh()
            }

    def mo_ta_dac_tinh(self) -> str:
        ten = [TEN_DAC_TINH.get(type(dt).__name__, type(dt).__name__)
               for dt in self.__danh_sach_dac_tinh]
        return ", ".join(ten) if ten else "Không có"
    #phương thức xuất thông tin sản phẩm
    def xuat_thong_tin_san_pham(self):
        return (
            f"Mã sản phẩm : {self.ma_san_pham}\n"
            f"Tên sản phẩm : {self.ten_san_pham}\n"
            f"Giá bán : {dinh_dang_tien(self.gia_ban)}\n"
            f"Trọng lượng : {self.trong_luong} kg\n"
            f"Đặc tính : {self.mo_ta_dac_tinh()}\n"
            )

# lớp trạng thái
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

# lớp Nhân Viên Giao Hàng
class NhanVienGiaoHang:
    
    # phương thức khởi tạo nhân viên giao hàng
    def __init__(self,ma_nhan_vien:str,ten_nhan_vien:str,so_don_dang_giao:int,gioi_han_don_hang:int):

        # gán dữ liệu trực tiếp , không để người dùng gán trực tiếp vì đây là thuộc tính duy nhất và không thay đổi
        if not ma_nhan_vien.strip():
            raise ValueError("[!] Lỗi : Mã nhân viên không được để trống")
        self.__ma_nhan_vien = ma_nhan_vien.strip()

        # gọi qua setter để kiểm tra dữ liệu rồi mới gán
        self.ten_nhan_vien = ten_nhan_vien
        self.so_don_dang_giao = so_don_dang_giao
        self.gioi_han_don_hang = gioi_han_don_hang

    # property cho mã nhân viên 
    @property 
    def ma_nhan_vien(self)->str:
        return self.__ma_nhan_vien
   

    # property cho tên nhân viên
    @property
    def ten_nhan_vien(self)->str:
        return self.__ten_nhan_vien
    @ten_nhan_vien.setter
    def ten_nhan_vien(self,Ten_nhan_vien):
        if Ten_nhan_vien.strip():
            self.__ten_nhan_vien = Ten_nhan_vien
        else:
            raise ValueError("[!] Lỗi : Tên nhân viên không được để trống")

    #property cho số đơn đang giao
    @property
    def so_don_dang_giao(self)->int:
        return self.__so_don_dang_giao
    @so_don_dang_giao.setter
    def so_don_dang_giao(self,So_don_dang_giao:int):
        if (not isinstance(So_don_dang_giao,int) or isinstance(So_don_dang_giao,bool) or So_don_dang_giao < 0):
            raise ValueError( "[!] Lỗi : Số đơn đang giao phải là số nguyên không âm")
        self.__so_don_dang_giao = So_don_dang_giao

    #property cho giới hạn đơn hàng 
    @property
    def gioi_han_don_hang(self)->int:
        return self.__gioi_han_don_hang
    @gioi_han_don_hang.setter
    def gioi_han_don_hang(self,Gioi_han_don_hang:int):
        if (not isinstance(Gioi_han_don_hang,int) or isinstance(Gioi_han_don_hang,bool) or Gioi_han_don_hang < 0):
            raise ValueError("[!] Lỗi : Giới hạn đơn hàng phải là số nguyên lớn hơn 0")
        self.__gioi_han_don_hang = Gioi_han_don_hang
    # phương thức kiểm tra sẵn sàng 
    def kiem_tra_san_sang(self)->bool:
        if(self.so_don_dang_giao < self.gioi_han_don_hang):
            return True
        return False

    # phương thức nhận đơn hàng
    def nhan_don_hang(self,ma_don_hang:str)->str:
        if not self.kiem_tra_san_sang():
            raise ValueError(f"Nhân viên {self.ten_nhan_vien} đã đủ {self.gioi_han_don_hang} đơn hàng" )
        self.so_don_dang_giao+=1
        return f"[->] Nhận đơn hàng có mã {ma_don_hang} thành công"
     
    # phương thức hoàn thành đơn 
    def giai_phong_don(self)->None:
        if self.so_don_dang_giao >0 :
            self.so_don_dang_giao -= 1

    # phương thức chuyển từ đối tượng sang dict để đọc file json
    def to_dict(self):
        return{
            "ma_nhan_vien":self.ma_nhan_vien,
            "ten_nhan_vien":self.ten_nhan_vien,
            "so_don_dang_giao":self.so_don_dang_giao,
            "gioi_han_don_hang":self.gioi_han_don_hang
            }

    # phương thức xuất thông tin nhân viên giao hàng
    def xuat_thong_tin_nhan_vien(self):
        return (
            f"Mã nhân viên       : {self.ma_nhan_vien}\n"
            f"Tên nhân viên      : {self.ten_nhan_vien}\n"
            f"Số đơn đang giao   : {self.so_don_dang_giao}\n"
            f"Giới hạn đơn hàng  : {self.gioi_han_don_hang}\n"
            )

# lớp chi tiết đơn hàng
class ChiTietDonHang:
    def __init__(self,san_pham:SanPham, so_luong:int, don_gia:float = None, trong_luong:float=None,phu_phi_don_vi:float=None):
        if not isinstance(san_pham,SanPham):
            raise ValueError("[!] Lỗi : không phải là sản phẩm ")
        self.__san_pham = san_pham
        if (not isinstance(so_luong,int) or isinstance(so_luong,bool) or so_luong <= 0):
            raise ValueError("[!] Lỗi : số lượng phải lớn hơn 0")
        self.__so_luong = so_luong
        if don_gia is None:
            don_gia = san_pham.gia_ban
        elif (not isinstance(don_gia,(int,float)) or don_gia <= 0):
            raise ValueError("[!] Lỗi : đơn giá bắt buộc phải lớn hơn 0")
        self.__don_gia = don_gia
        self.__trong_luong = san_pham.trong_luong if trong_luong is None else trong_luong
        self.__phu_phi_don_vi = san_pham.tinh_phu_phi() if phu_phi_don_vi is None else phu_phi_don_vi
    

    # property cho san pham
    @property 
    def san_pham(self):
        return self.__san_pham
    # property cho so luong
    @property 
    def so_luong(self):
        return self.__so_luong
    # property cho don gia
    @property 
    def don_gia(self):
        return self.__don_gia
    @property 
    def trong_luong(self):
        return self.__trong_luong
    @property 
    def phu_phi_don_vi(self):
        return self.__phu_phi_don_vi
    # phương thức tính thành tiền
    def thanh_tien(self)->float:
        return round(self.__don_gia*self.__so_luong)
    #phương thức xuất chi tiết đơn hàng
        #phương thức xuất chi tiết đơn hàng
    def xuat_thong_tin_chi_tiet_don_hang(self) -> str:
        return (
            f"    - {self.san_pham.ma_san_pham} | {self.san_pham.ten_san_pham}\n"
            f"      Số lượng    : {self.so_luong}\n"
            f"      Đơn giá     : {dinh_dang_tien(self.don_gia)}\n"
            f"      Thành tiền  : {dinh_dang_tien(self.thanh_tien())}\n"
            f"      Trọng lượng : {self.trong_luong} kg\n"
            f"      Đặc tính    : {self.san_pham.mo_ta_dac_tinh()}\n"
        )

# lớp Đơn Hàng
class DonHang:
    TRANG_THAI_KET_THUC = {TrangThai.THANH_CONG, TrangThai.HOAN_TRA, TrangThai.DA_HUY}
    # phương thức khởi tạo 
    def __init__(self,ma_don_hang:str,khach_hang:KhachHang,khoang_cach:float,
                 danh_sach_san_pham:list[ChiTietDonHang],
                 trang_thai:str=TrangThai.CHO_XAC_NHAN,ngay_tao:datetime = None, lich_su =None
                 ):

        # gán dữ liệu trực tiếp , không để người dùng gán trực tiếp vì đây là thuộc tính duy nhất và không thay đổi
        if not ma_don_hang.strip() :
            raise ValueError("[!] Lỗi : Mã đơn hàng không được để trống")
        if not isinstance(khach_hang,KhachHang):
            raise ValueError("[!] Lỗi : Đơn hàng phải gắn với một khách hàng hợp lệ")
        self.__ma_don_hang = ma_don_hang.strip()
        self.__khach_hang = khach_hang
        self.__danh_sach_san_pham = list(danh_sach_san_pham)
        self.__trang_thai = TrangThai(trang_thai)
        
        if not isinstance(khoang_cach,(int,float)) or khoang_cach < 0:
            raise ValueError("[!] Lỗi : Khoảng cách giao hàng không được âm")
        self.__khoang_cach = khoang_cach
        if ngay_tao is None:
           self.__ngay_tao = datetime.now()
        elif isinstance(ngay_tao,str):
            self.__ngay_tao = datetime.fromisoformat(ngay_tao)
        else:
            self.__ngay_tao = ngay_tao
        if lich_su is None: 
           self.__lich_su_cap_nhat = [(self.__ngay_tao, self.__trang_thai)]
        else:
            self.__lich_su_cap_nhat = [(datetime.fromisoformat(t),TrangThai(s)) for t,s in lich_su]
        self.__nhan_vien_giao_hang = None

       
    
    @property 
    def ma_don_hang(self)->str:
        return self.__ma_don_hang

    @property 
    def khach_hang(self):
        return self.__khach_hang
    # @khach_hang.setter 
    # def khach_hang(self,khach_hang : KhachHang):
    #     self.__khach_hang = khach_hang

    @property 
    def danh_sach_san_pham(self)->list:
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

    def khoi_phuc_nhan_vien(self, nhan_vien:NhanVienGiaoHang):
        """CHỈ dùng khi nạp file: gán NV mà không chiếm slot."""
        if not isinstance(nhan_vien, NhanVienGiaoHang): raise ValueError("[!] Lỗi : không phải nhân viên")
        self.__nhan_vien_giao_hang = nhan_vien
    
    # phương thức thêm sản phẩm
    def them_chi_tiet_don_hang(self,chi_tiet_don_hang:ChiTietDonHang)->str:
        if not isinstance(chi_tiet_don_hang,ChiTietDonHang):
            raise ValueError("[!] Lỗi : không phải đối tượng chi tiết đơn hàng")
        if self.__trang_thai != TrangThai.CHO_XAC_NHAN:
            raise ValueError("[!] Lỗi : chỉ được thêm xác sản phẩm chờ xác nhận")
        self.__danh_sach_san_pham.append(chi_tiet_don_hang)
        return f"[->] Thêm {chi_tiet_don_hang.san_pham.ma_san_pham} vào danh sách sản phẩm thành công"

    # phương thức cập nhật trạng thái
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
        self.__lich_su_cap_nhat.append((datetime.now(),trang_thai_moi))
        if trang_thai_moi in self.TRANG_THAI_KET_THUC and self.nhan_vien_giao_hang is not None:
            self.__nhan_vien_giao_hang.giai_phong_don()

    # phương thức tính tổng tiền
    def tinh_tong_tien_va_phi(self):
        
        tong_tien = sum(ct.thanh_tien() for ct in self.__danh_sach_san_pham)
        tong_kg = sum(ct.trong_luong*ct.so_luong for ct in self.__danh_sach_san_pham)
        tong_phu_phi = sum(ct.phu_phi_don_vi*ct.so_luong for ct in self.__danh_sach_san_pham)

        tong_phi = tong_kg*PHI_MOI_KG+ self.__khoang_cach*PHI_MOI_KM+tong_phu_phi
        return round(tong_tien,2),round(tong_phi,2)

    # phương thức phân chia nhân viên giao hàng 
    def phan_cong_nhan_vien(self,nhan_vien:NhanVienGiaoHang):
        if not isinstance(nhan_vien,NhanVienGiaoHang):
            raise ValueError("[!] Lỗi : Không phải là nhân viên giao hàng")

        if self.__trang_thai in self.TRANG_THAI_KET_THUC:
            raise ValueError("[!] Lỗi : Đơn đã kết thúc , không thể phân công")

        if nhan_vien is self.nhan_vien_giao_hang:
            return  # nếu như phân công lại người cũ thì mình không cần phải phân công nữa

        nhan_vien.nhan_don_hang(self.ma_don_hang)
        if self.__nhan_vien_giao_hang is not None:
            self.__nhan_vien_giao_hang.giai_phong_don()
        self.__nhan_vien_giao_hang = nhan_vien
       
    # phương thức tính doanh thu theo sản phẩm trong từng đơn hàng
    def tinh_doanh_thu_theo_san_pham(self) -> dict[str,float] :
        ket_qua ={}
        for chitiet in self.__danh_sach_san_pham:
            ma =  chitiet.san_pham.ma_san_pham
            ket_qua[ma] = ket_qua.get(ma,0) + chitiet.thanh_tien()

        return ket_qua

    # phương thức chuyển từ đối tượng sang dict để đọc file json
    def to_dict(self):
        return {
            "ma_don_hang":self.ma_don_hang,
            "ma_khach_hang":self.khach_hang.ma_khach_hang,
            "khoang_cach":self.__khoang_cach,
            "danh_sach_san_pham":[{"ma_san_pham": ct.san_pham.ma_san_pham, "so_luong":ct.so_luong,"don_gia":ct.don_gia,"trong_luong":ct.trong_luong,"phu_phi":ct.phu_phi_don_vi} for ct in self.__danh_sach_san_pham],
            "ma_nhan_vien":self.nhan_vien_giao_hang.ma_nhan_vien if self.nhan_vien_giao_hang else None,
            "trang_thai":self.trang_thai.value,
            "ngay_tao":self.ngay_tao.isoformat(),
            "lich_su": [[t.isoformat(), s.value] for t, s in self.__lich_su_cap_nhat]
            }

    # phương thức xuất thông tin của đơn hàng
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




class HeThongQuanLy:
    def __init__(self,db_folder="data"):
        self.db_folder = db_folder
        os.makedirs(self.db_folder, exist_ok=True)

        self.__danh_sach_don_hang: list[DonHang] = []
        self.__danh_sach_nhan_vien : list[NhanVienGiaoHang] = []
        self.__danh_sach_khach_hang: list[KhachHang] = []
        self.__danh_sach_san_pham : list[SanPham] = []

        try:
            self.tai_du_lieu_len()
        except FileNotFoundError:
            raise FileNotFoundError("[!] Lỗi : không tìm thấy file để đọc")

        
    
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
    
    # (Bỏ đoạn này vào trong class HeThongQuanLy)
    def lay_duong_dan_file(self, ten_file_goc):
        """Ưu tiên nạp dữ liệu từ file _out.json (nếu có), nếu không thì nạp file gốc"""
        file_out = f"{self.db_folder}/{ten_file_goc}_out.json"
        file_goc = f"{self.db_folder}/{ten_file_goc}.json"
        
        if os.path.exists(file_out):
            return file_out
        return file_goc

    def doc_danh_sach(self, ten_file_goc):
        # Lấy file lên và kiểm tra xem có phải List không
        du_lieu = DuLieu.doc_file_json(self.lay_duong_dan_file(ten_file_goc), [])
        if not isinstance(du_lieu, list):
            raise ValueError(f"[!] Lỗi: file '{ten_file_goc}' phải chứa một danh sách (bắt đầu bằng ngoặc vuông [])")
        return du_lieu

    # phương thức lưu dữ liệu 
    def luu_du_lieu(self):
        DuLieu.ghi_file_json([k.to_dict() for k in self.__danh_sach_khach_hang],f"{self.db_folder}/khach_hang_out.json")
        DuLieu.ghi_file_json([sp.to_dict() for sp in self.__danh_sach_san_pham],f"{self.db_folder}/san_pham_out.json")
        DuLieu.ghi_file_json([nv.to_dict() for nv in self.__danh_sach_nhan_vien],f"{self.db_folder}/nhan_vien_out.json")
        DuLieu.ghi_file_json([dh.to_dict() for dh in self.__danh_sach_don_hang],f"{self.db_folder}/don_hang_out.json")

    # phương thức tải dữ liệu lên từ file 
    def tai_du_lieu_len(self):
        try:
                    """
                    Dọn dẹp danh sách cũ , tránh tình trạng ghi đè và nhân đôi dữ liệu
                    """
                    self.danh_sach_don_hang.clear()
                    self.danh_sach_khach_hang.clear()
                    self.danh_sach_nhan_vien.clear()
                    self.danh_sach_san_pham.clear()
            
                    #1.KhachHang
                    for kh in self.doc_danh_sach("khach_hang"):
                        self.__danh_sach_khach_hang.append(KhachHang(kh["ma_khach_hang"],kh["ten_khach_hang"],kh["so_dien_thoai"],kh["dia_chi"]))
            
                    #2.SanPham
                    for sp in self.doc_danh_sach("san_pham"):
                        san_pham = SanPham(sp["ma_san_pham"],sp["ten_san_pham"],sp["gia_ban"],sp["trong_luong"])
                        if "DacTinhDeVo" in sp["dac_tinh"] : san_pham.them_dac_tinh(DacTinhDeVo())
                        if "DacTinhGiaTriCao" in sp["dac_tinh"] : san_pham.them_dac_tinh(DacTinhGiaTriCao())
                        self.__danh_sach_san_pham.append(san_pham)
            
                    #3.NhanVienGiaoHang
                    for nv in self.doc_danh_sach("nhan_vien"):
                        self.__danh_sach_nhan_vien.append(NhanVienGiaoHang(nv["ma_nhan_vien"],nv["ten_nhan_vien"],nv["so_don_dang_giao"],nv["gioi_han_don_hang"]))
            
                    #4.DonHang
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
                         
                         # Khôi phục quan hệ nhân viên - đơn hàng
                         # mà không tăng số đơn lần thứ hai.
                         if nv is not None:
                            dh_moi.khoi_phuc_nhan_vien(nv)
                         self.__danh_sach_don_hang.append(dh_moi)
        except (KeyError,TypeError,AttributeError) as e:
            # Bắt lỗi nếu file JSON bị thiếu thuộc tính (VD: mất cột dia_chi)
            raise ValueError(f"[!] Lỗi: Dữ liệu trong file bị thiếu hoặc sai trường dữ liệu ({type(e).__name__}: {e})")
    
        
            


    # phương thức thêm đơn hàng
    def them_don_hang(self,don_hang:DonHang)->str:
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

    # phương thức thêm khách hàng
    def them_khach_hang(self,khach_hang:KhachHang)->str:
        for kh in self.__danh_sach_khach_hang:
            if kh.ma_khach_hang.lower() == khach_hang.ma_khach_hang.lower():
                raise ValueError("[!] Lỗi : Mã khách hàng này đã tồn tại rồi , không thể thêm được nữa")
            if kh.so_dien_thoai == khach_hang.so_dien_thoai :
                raise ValueError("[!] Lỗi : Số điện thoại này đã tồn tại rồi , không thể thêm vào được nữa")

        self.__danh_sach_khach_hang.append(khach_hang)
        self.luu_du_lieu()
        return f"[->] Đã thêm khách hàng mã {khach_hang.ma_khach_hang} với số điện thoại {khach_hang.so_dien_thoai} vào thành công"

    # phương thức thêm sản phầm
    def them_san_pham(self,san_pham:SanPham)->str:
        for sp in self.__danh_sach_san_pham:
            if sp.ma_san_pham.lower() == san_pham.ma_san_pham.lower() :
                raise ValueError("[!] Lỗi : sản phẩm này đã tồn tại trong danh sách sản phầm rồi , không thêm vào được nữa")
        self.__danh_sach_san_pham.append(san_pham)
        self.luu_du_lieu()
        return f"[->] Đã thêm sản phẩm mã {san_pham.ma_san_pham} vào thành công"

    # phương thức thêm nhân viên
    def them_nhan_vien(self,nhan_vien:NhanVienGiaoHang)->str:
        for nv in self.__danh_sach_nhan_vien:
            if nv.ma_nhan_vien.lower() == nhan_vien.ma_nhan_vien.lower():
                raise ValueError("[!] Lỗi : mã nhân viên này đã tồn tại trong danh sách nhân viên rồi")
        self.__danh_sach_nhan_vien.append(nhan_vien)
        self.luu_du_lieu()
        return f"Đã thêm nhân viên {nhan_vien.ma_nhan_vien} thành công "


    # phương thức tìm khách hàng theo mã
    def tim_khach_hang_theo_ma(self,ma_khach_hang:str)->KhachHang:
        ma = ma_khach_hang.strip().lower()
        for kh in self.__danh_sach_khach_hang:
            if kh.ma_khach_hang.lower() == ma:
                return kh
        raise ValueError(f"[!] Lỗi : không tìm thấy khách hàng mã {ma} trong danh sách khách hàng")

    # phương thức xóa khách hàng
    def xoa_khach_hang(self,ma_khach_hang:str)->str:
        kh_can_xoa = self.tim_khach_hang_theo_ma(ma_khach_hang)
        for dh in self.__danh_sach_don_hang:
            if dh.khach_hang == kh_can_xoa :
                raise ValueError(f"[!] Lỗi : khách hàng còn đơn {dh.ma_don_hang}, không thể xóa được")
        self.__danh_sach_khach_hang.remove(kh_can_xoa)
        self.luu_du_lieu()
        return f"[->] Đã xóa thành công khách hàng mã {kh_can_xoa.ma_khach_hang} khỏi danh sách khách hàng"

     # phương thức tìm nhân viên theo mã
    def tim_nhan_vien_theo_ma(self,ma_nhan_vien:str)->NhanVienGiaoHang:
        ma = ma_nhan_vien.strip().lower()
        for nv in self.__danh_sach_nhan_vien:
            if nv.ma_nhan_vien.lower() == ma:
                return nv
        raise ValueError(f"[!] Lỗi : không tìm thấy nhân viên mã {ma} trong danh sách nhân viên")

    # phương thức xóa nhân viên
    def xoa_nhan_vien(self,ma_nhan_vien:str)->str:
        nv_can_xoa = self.tim_nhan_vien_theo_ma(ma_nhan_vien)
        for dh in self.__danh_sach_don_hang:
            if dh.nhan_vien_giao_hang == nv_can_xoa :
                raise ValueError(f"[!] Lỗi : nhân viên này còn đơn hàng đang giao {dh.ma_don_hang} , không thể xóa")
        self.__danh_sach_nhan_vien.remove(nv_can_xoa)
        self.luu_du_lieu()
        return f"[->] Đã xóa thành công nhân viên mã {nv_can_xoa.ma_nhan_vien} ra khỏi danh sách nhân viên"

     # phương thức tìm sản phẩm theo mã
    def tim_san_pham_theo_ma(self,ma_san_pham:str)->SanPham:
        ma = ma_san_pham.strip().lower()
        for sp in self.__danh_sach_san_pham:
            if sp.ma_san_pham.lower() == ma:
                return sp
        raise ValueError(f"[!] Lỗi : không tìm thấy sản phẩm mã {ma} trong danh sách sản phẩm")

    # phương thức xóa sản phẩm
    def xoa_san_pham(self,ma_san_pham:str)->str:
        sp_can_xoa = self.tim_san_pham_theo_ma(ma_san_pham)
        for dh in self.__danh_sach_don_hang:
            for ct in dh.danh_sach_san_pham:
                if ct.san_pham == sp_can_xoa:
                   raise ValueError(f"[!] Lỗi : sản phẩm này đang được giao ở đơn hàng mã {dh.ma_don_hang}, không thể xóa")
        self.__danh_sach_san_pham.remove(sp_can_xoa)
        self.luu_du_lieu()
        return f"[->] Đã xóa thành công sản phẩm mã {sp_can_xoa.ma_san_pham}"

    # phương thức cập nhật thông tin cho khách hàng
    def update_khach_hang(self,new_khach_hang:KhachHang)->str:
        kh_cu = self.tim_khach_hang_theo_ma(new_khach_hang.ma_khach_hang)
        for kh in self.__danh_sach_khach_hang:
            if kh is not kh_cu and kh.so_dien_thoai == new_khach_hang.so_dien_thoai:
                raise ValueError(f"[!] Lỗi : số điện thoại {kh.so_dien_thoai} đã thuộc về một khách hàng khác")
        kh_cu.ten_khach_hang = new_khach_hang.ten_khach_hang
        kh_cu.so_dien_thoai = new_khach_hang.so_dien_thoai
        kh_cu.dia_chi = new_khach_hang.dia_chi
        self.luu_du_lieu()
        return f"[->] Đã cập nhật thành công thông tin của khách hàng mã {kh_cu.ma_khach_hang}"
        

    # phương thức cập nhật thông tin cho nhân viên
    def update_nhan_vien(self,new_nhan_vien:NhanVienGiaoHang)->str:
        nv = self.tim_nhan_vien_theo_ma(new_nhan_vien.ma_nhan_vien)
        if new_nhan_vien.gioi_han_don_hang < nv.so_don_dang_giao:
            raise ValueError("[!] Lỗi : giới hạn mới nhỏ hơn số đơn nhân viên đang giao")
        nv.ten_nhan_vien = new_nhan_vien.ten_nhan_vien
        nv.gioi_han_don_hang = new_nhan_vien.gioi_han_don_hang
        self.luu_du_lieu()
        return f"[->] Đã cập nhật nhân viên {nv.ma_nhan_vien}"
        
     
    # phương thức cập nhật thông tin cho sản phẩm
    def update_san_pham(self,new_san_pham:SanPham)->str:
        for sp in self.__danh_sach_san_pham:
            if sp.ma_san_pham.lower() ==  new_san_pham.ma_san_pham.lower():
                sp.ten_san_pham = new_san_pham.ten_san_pham
                sp.gia_ban = new_san_pham.gia_ban
                sp.trong_luong = new_san_pham.trong_luong
                sp.dat_lai_dac_tinh(new_san_pham.danh_sach_dac_tinh)
                self.luu_du_lieu()
                return f"[->] Đã cập nhật thành công thông tin của sản phẩm mã {sp.ma_san_pham}"
        raise ValueError(f"[!] Lỗi : không có sản phầm mã {new_san_pham.ma_san_pham} trong danh sách sản phẩm để cập nhật thông tin")




    # phương thức lọc đơn hàng theo các biến mã đơn hàng || mã khách hàng || trạng thái || ngày tạo
    def loc_don_hang(self,ma_don_hang:str="",ma_khach_hang:str="",trang_thai:str=None, ngay_tao:date = None)->list[DonHang]:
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
            # nếu có nhập mã đơn nhưng không khớp thì bỏ qua không cần tìm kiếm nữa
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

    # phương thức tìm kiếm đơn hàng theo mã đơn hàng 
    def tim_don_hang_theo_ma(self,ma_don_hang:str)->DonHang:
        ma = ma_don_hang.strip().lower()
        if not ma:
            raise ValueError("[!] Lỗi : mã đơn hàng muốn tìm kiếm không được để trống")

        for dh in self.__danh_sach_don_hang:
            if dh.ma_don_hang.lower() == ma:
                return dh
        raise ValueError(f"[!] Lỗi : không tìm thấy {ma_don_hang} trong danh sách đơn hàng")
     
    # phương thức xóa một đơn hàng theo mã đơn hàng
    def xoa_don_hang(self,ma_don_hang:str)->None:
        don_hang = self.tim_don_hang_theo_ma(ma_don_hang)
        if don_hang.trang_thai != TrangThai.DA_HUY:
            raise ValueError("[!] Lỗi : chỉ được xóa các đơn ở trạng thái đã hủy thôi")
        self.__danh_sach_don_hang.remove(don_hang)
        self.luu_du_lieu()

    # phương thức thống kê doanh thu
    def thong_ke_doanh_thu(self)->dict:
        thong_ke = {}
        for dh in self.__danh_sach_don_hang:
            if dh.trang_thai != TrangThai.THANH_CONG:
                continue
            for ma,tien in dh.tinh_doanh_thu_theo_san_pham().items():
                thong_ke[ma] = thong_ke.get(ma,0)+tien
        return thong_ke

    # phương thức thống kê tỷ lệ giao
    def thong_ke_ty_le_giao(self) -> float :
        if not self.__danh_sach_don_hang:
            return 0.0
        so_don_thanh_cong = sum(1 for dh in self.__danh_sach_don_hang if dh.trang_thai == TrangThai.THANH_CONG)
        so_don_hoan_tra = sum(1 for dh in self.__danh_sach_don_hang if dh.trang_thai == TrangThai.HOAN_TRA )

        mau_so = so_don_thanh_cong + so_don_hoan_tra
        
        return 0.0 if mau_so == 0 else so_don_thanh_cong/mau_so*100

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
    
# hàm main chạy để test 
if __name__ == "__main__":
    # Khởi tạo hệ thống (sẽ tự động đọc từ JSON nếu có)
    try:
        hs = HeThongQuanLy()
        print("[*] Hệ thống khởi động thành công và đã nạp dữ liệu!")
    except (FileNotFoundError, PermissionError, ValueError) as e:
        print(e)
        print("[!] Không thể khởi động, hãy kiểm tra lại các file trong thư mục data")
        hs = None                    # không có hệ thống thì vòng lặp bên dưới không chạy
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
                    
                    # Tạo chi tiết đơn hàng
                    chi_tiet = ChiTietDonHang(san_pham=sp, so_luong=so_luong)
                    danh_sach_chi_tiet.append(chi_tiet)
                    
                    tiep_tuc = input("Bạn có muốn thêm sản phẩm khác vào đơn này không? (y/n): ").strip().lower()
                    if tiep_tuc != 'y':
                        break
                
                # Tạo đơn hàng
                dh_moi = DonHang(ma_don_hang=ma_dh, khach_hang=kh, khoang_cach=khoang_cach, danh_sach_san_pham=danh_sach_chi_tiet)
                
                # Phân công nhân viên (Tùy chọn)
                ma_nv = input("Nhập mã nhân viên giao hàng (bỏ trống nếu chưa muốn phân công): ").strip()
                if ma_nv:
                    nv = hs.tim_nhan_vien_theo_ma(ma_nv)
                    dh_moi.phan_cong_nhan_vien(nv)
                    hs.luu_du_lieu()
                    # Chuyển trạng thái để hợp lệ logic
                    dh_moi.cap_nhat_trang_thai(TrangThai.DA_XAC_NHAN)
                    dh_moi.cap_nhat_trang_thai(TrangThai.DANG_GIAO)
                
                # Thêm vào hệ thống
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
                    # Format thời gian dễ đọc (VD: 15/10/2026 08:30:00)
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
                # Vì hàm xoa_don_hang của bạn trả về None thay vì chuỗi, ta sẽ tự in câu thông báo
                hs.xoa_don_hang(ma_dh)
                print(f"[->] Đã xóa thành công đơn hàng {ma_dh} khỏi hệ thống.")
            except ValueError as e:
                print(e)
        elif chon == "13":
            print("\n--- CHẠY DỮ LIỆU TẠO BẰNG RANDOM (MÔI TRƯỜNG TEST) ---")
            try:
                # 1. Sinh file JSON mới chứa toàn bộ dữ liệu random vào thư mục data_mau
                tao_du_lieu_mau("data_mau")
                # 2. Bẻ lái hệ thống sang thư mục data_mau
                hs.db_folder = "data_mau"
                # 3. Nạp lại dữ liệu từ thư mục mới vào RAM
                hs.tai_du_lieu_len()
                print("[->] Đã chuyển đổi thành công! Hiện bạn đang thao tác trên DỮ LIỆU MẪU.")
                print("     Mọi thao tác Thêm/Xóa/Sửa lúc này sẽ không ảnh hưởng tới dữ liệu gốc.")
            except Exception as e:
                print(f"[!] Quá trình sinh dữ liệu thất bại: {e}")

        elif chon == "14":
            print("\n--- KHÔI PHỤC DỮ LIỆU GỐC (MÔI TRƯỜNG PROD) ---")
            try:
                # 1. Bẻ lái hệ thống quay về thư mục gốc
                hs.db_folder = "data"
                # 2. Nạp lại toàn bộ dữ liệu từ thư mục data vào RAM
                hs.tai_du_lieu_len()
                print("[->] Đã khôi phục và chuyển về không gian làm việc DỮ LIỆU GỐC!")
            except Exception as e:
                print(f"[!] Quá trình khôi phục thất bại: {e}")

        elif chon == "0":
            print("\n[*] Đã kết thúc chương trình. Tạm biệt!")
            break

        else:
            print("\n[!] Lựa chọn không hợp lệ, vui lòng chọn từ 0 đến 14.")
            
        # Dừng màn hình một chút để người dùng đọc kết quả trước khi in lại Menu
        input("\n... Nhấn Enter để tiếp tục ...")
   