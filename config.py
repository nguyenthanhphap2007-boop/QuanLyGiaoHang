"""
Các hằng số và hàm bổ trợ chung cho toàn bộ dự án
"""
from datetime import datetime
import re
# ================= CÁC HẰNG SỐ =================
PHI_MOI_KG   = 5_000
PHI_MOI_KM   = 2_000
PHI_DE_VO    = 25_000
TY_LE_BAO_HIEM = 0.05

TEN_DAC_TINH = {
    "DacTinhDeVo": "Dễ vỡ",
    "DacTinhGiaTriCao": "Giá trị cao",
}

# ================= DANH SÁCH DỮ LIỆU ĐỂ RANDOM =================
HO_LIST = ["Nguyễn","Lê","Trần","Phạm","Lý","Hoàng","Huỳnh","Phan","Vũ","Võ"]
TEN_DEM_LIST = ["Ái","An","Bảo","Hải","Linh","Khánh","Như","Nhã","Minh","Phương","Ngọc","Vân","Thảo","Nhã","Đức","Hữu","Quang","Thiện","Nguyên","Phong","Tuấn","Duy","Hoàng"]
TEN_LIST = ["Anh","Bách","Chiến","Dũng","Khánh","Hải","Khôi","Long","Văn","Nam","Tuấn","Toàn","Ngữ","Pháp","Hòa","Quân","Phúc","Đức","Hiền","Kiên","Kiệt"]
DIA_CHI_LIST = ["Hà Nội","Hồ Chí Minh","Đà Nẵng","Cần Thơ","Khánh Hòa","Vũng Tàu","Cà Mau","Hải Phòng","Đồng Nai","Bình"
"Dương","Quảng Trị","Sơn La","Tây Ninh","Thái Nguyên","Thanh Hóa","Tuyên Quang"]
SAN_PHAM_NAME_LIST = ["Laptop", "Điện thoại", "Tivi", "Bàn phím", "Chuột", "Tai nghe", "Balo", "Sách", "Đồng hồ", "Giày"]




# ================= CÁC HÀM TIỆN ÍCH DÙNG CHUNG =================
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

def dinh_dang_tien(so_tien: float) -> str:
    return f"{so_tien:,.0f} đ"          # 350000.0 -> 350,000 đ

def dinh_dang_thoi_gian(thoi_gian) -> str:
    return thoi_gian.strftime("%d/%m/%Y %H:%M")   # 2026-10-18T08:30:00 -> 18/10/2026 08:30

def la_mat_khau_hop_le(mat_khau:str)->bool:
    mat_khau = mat_khau.strip()
    if mat_khau == "":
        raise ValueError("[!] Lỗi : mật khẩu không được để trống")
        
    if len(mat_khau) < 8 or len(mat_khau) > 26 :
        raise ValueError("[!] Lỗi : mật khẩu phải có độ dài tối thiểu là 8 ký tự và tối đa là 26 ký tự")
        
    if re.search(r"\s",mat_khau):
        raise ValueError("[!] Lỗi : mật khẩu không được chứa khoảng trắng")
        
    if ":" in mat_khau :
        raise ValueError("[!] Lỗi : mật khẩu không được chứa dấu 2 chấm")
        
    if mat_khau.startswith("."):
        raise ValueError("[!] Lỗi : mật khẩu không được bắt đầu bằng dấu '.'")
        
    if not re.search(r"[a-z]",mat_khau):
        raise ValueError("[!] Lỗi : mật khẩu phải chứa ít nhất một ký tự chữ cái")   
        
    if not re.search(r"[A-Z]",mat_khau):
        raise ValueError("[!] Lỗi : mật khẩu phải chứa ít nhất một ký tự viết hoa")
       
    if not re.search(r"[!@#$%^&*(){}_\-+|.]",mat_khau):
        raise ValueError("[!] Lỗi : mật khẩu phải chứa ít nhất một ký tự đặc biệt")
        
    return True
     

