"""Bài N3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BonPhia, DoDai, MoTa
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

Z_NHO = MoTa(lambda g: g.strip().lstrip("-").isdigit() and 1 <= int(g) <= 100, "một số nguyên từ 1 đến 100")

k = BaiKiemCss(__file__, "N3")
k.bo_khung(tieu_de="Thực đơn quán lẩu Khói Chiều")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.lien_ket_trong_trang()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s07()
k.absolute_dan_trang()
k.nhom("Phần đầu trang, nhãn, nút")
k.kieu_thang_s08("header", {"position": "sticky", "top": DoDai("0"), "z-index": Z_NHO}, "Phần đầu trang dính ở mép trên, thứ tự lớp nhỏ")
k.diem_tua(".new-tag", ".menu-item", "Nhãn Món mới tuyệt đối, điểm tựa là thẻ món chứa nó", so=2)
k.kieu_thang_s08(".new-tag", {"top": DoDai("0.75rem"), "right": DoDai("0.75rem"), "margin": BonPhia("0")},
                 "Nhãn cách viền trên, viền phải 0.75rem, lề 0", so=2)
k.kieu_thang_s08(".menu-item", {"position": "relative"}, "Thẻ món làm điểm tựa, không dời", so=4)
k.kieu_thang_s08(".call-button", {"position": "fixed", "right": DoDai("1rem"), "bottom": DoDai("1rem"), "z-index": Z_NHO},
                 "Nút Gọi đặt bàn cố định ở góc dưới bên phải khung nhìn, có thứ tự lớp nhỏ")
k.canh_hop("footer", "padding", {"bottom": "5rem"}, "Chân trang có đệm dưới 5rem để nút không che chữ khi cuộn hết trang")
k.ket_luan()
