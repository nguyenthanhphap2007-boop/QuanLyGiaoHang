import json
import os
import shutil 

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
        DuLieu.luu_du_file(filename_out)
        tam = filename_out + ".tmp"
        try:
            with open(tam, "w", encoding="utf-8") as out:
                json.dump(du_lieu, out, ensure_ascii=False, indent=4)
            os.replace(tam, filename_out)                    # file thật luôn nguyên vẹn
        except OSError as ex:
            raise OSError(f"[!] Lỗi : lỗi hệ thống khi ghi '{filename_out}': {ex}") from ex

    @staticmethod
    def luu_du_file(filename_out):
        if os.path.exists(filename_out):
           shutil.copy2(filename_out, filename_out + ".bak")