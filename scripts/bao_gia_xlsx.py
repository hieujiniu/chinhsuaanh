# Tạo bảng báo giá Excel cho Hala Mart (giá từ ruoungoaicucminh.com ngày 15/12/2026)
import sys, os, glob
from PIL import Image as PI, ImageChops
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XI
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.comments import Comment
IMG, OUT, TMP = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(TMP, exist_ok=True)
items = [
 ("1671","La Chèvre d’Or Brandy XO – Dê Vàng","Brandy XO · Rượu linh vật",3500000),
 ("XR21","Johnnie Walker XR 21 Năm – Hộp quà Tết 2027","Blended Scotch Whisky 21 năm · 750ml · Hộp quà Tết 2027",3550000),
 ("2052","Mortlach 12YO – Hộp quà Tết 2027","Single Malt Scotch Whisky · Hộp quà Tết 2027",2500000),
 ("1810","Glenfiddich 18 Năm – Hộp quà Tết 2027","Single Malt Scotch Whisky · Hộp quà Tết 2027",2900000),
 ("752","Chivas 12 Box 2027","Chivas Regal 12 năm · 750ml · 40% · Hộp quà Tết 2027",800000),
 ("757","Chivas 18 Box Blue Signature 2027","Chivas Regal 18 năm Blue Signature · 750ml · 40% · Hộp quà Tết 2027",1980000),
 ("1252","Chivas 18 Box 2027","Chivas Regal 18 năm Gold Signature · Hộp quà Tết 2027",1670000),
 ("755","Chivas 21 Box 2027","Chivas Royal Salute 21 năm · 750ml · 40% · Hộp quà Tết 2027",3400000),
 ("2118","Johnnie Walker Red Label Box 2027","Blended Scotch Whisky · Hộp quà Tết 2027",440000),
 ("1522","Johnnie Walker Black Label Box 2027","Blended Scotch Whisky 12 năm · Hộp quà Tết 2027",770000),
 ("1900","Johnnie Walker Gold Label","Blended Scotch Whisky · Scotland",950000),
 ("1906","Johnnie Walker XR 19 Năm – Hộp quà Tết 2027","Blended Scotch Whisky · Hộp quà Tết 2027",2500000),
]
RED, GOLD, CREAM = "8A1C1C", "E9CF8A", "FBF7EE"
F = lambda **k: Font(name="Arial", **k)
thin = Side(style="thin", color="D9C9A3"); BD = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = Workbook(); ws = wb.active; ws.title = "Báo giá"
for col, w in zip("ABCDEFG", [6, 14, 50, 16, 10, 18, 4]): ws.column_dimensions[col].width = w
ws.sheet_view.showGridLines = False

def prep(path, box, name, crop=True):
    im = PI.open(path).convert("RGB")
    if crop:
        bb = ImageChops.difference(im, PI.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
        if bb: im = im.crop(bb)
    im.thumbnail((box[0]*3, box[1]*3)); p = f"{TMP}/{name}.png"; im.save(p)
    x = XI(p); s = min(box[0]/im.width, box[1]/im.height); x.width, x.height = im.width*s, im.height*s
    return x

# Đầu trang
dark = PatternFill("solid", fgColor="0D0D0D")
for r in range(1, 6):
    ws.row_dimensions[r].height = 17
    for c in "ABCDEF": ws[f"{c}{r}"].fill = dark
lg = prep(f"{IMG}/logo-lon.png", (120, 80), "logo", crop=False); ws.add_image(lg, "A1")
info = ["CÚC MINH KHÔI WINE & SPIRITS · HKD Cúc Minh Khôi · ĐKKD: 049090025682",
        "CN1: 62 Huỳnh Thúc Kháng, P. Tam Kỳ, TP. Đà Nẵng",
        "CN2: 12 Nguyễn Biểu, P. An Khê, TP. Đà Nẵng",
        "Hotline/Zalo: 0359 230 390 · Hotline 2: 0909 617 728",
        "Email: ruoucucminh@gmail.com · Website: ruoungoaicucminh.com"]
for i, t in enumerate(info, 1):
    ws.merge_cells(f"C{i}:F{i}"); c = ws[f"C{i}"]; c.value = t
    c.font = F(bold=(i == 1), color=GOLD if i == 1 else "EEEEEE", size=10); c.alignment = Alignment(vertical="center")
ws.row_dimensions[6].height = 8
ws.merge_cells("A7:F7"); ws["A7"] = "BẢNG BÁO GIÁ"; ws["A7"].font = F(bold=True, size=22, color=RED)
ws["A7"].alignment = Alignment(horizontal="center"); ws.row_dimensions[7].height = 32
ws.merge_cells("A8:F8"); ws["A8"] = "Rượu ngoại chính hãng & hộp quà Tết 2027"
ws["A8"].font = F(italic=True, size=10, color="555555"); ws["A8"].alignment = Alignment(horizontal="center")
ws.merge_cells("A9:C9"); ws["A9"] = "Kính gửi: HALA MART"; ws["A9"].font = F(bold=True, size=11)
ws.merge_cells("D9:F9"); ws["D9"] = "Đà Nẵng, ngày 15 tháng 12 năm 2026"; ws["D9"].font = F(size=10)
ws["D9"].alignment = Alignment(horizontal="right"); ws.row_dimensions[9].height = 22

# Bảng
H = 11
heads = ["STT", "Hình ảnh", "Tên sản phẩm", "Đơn giá (VNĐ)", "Số lượng", "Thành tiền (VNĐ)"]
for i, h in enumerate(heads):
    c = ws.cell(H, i+1, h); c.font = F(bold=True, color="FFFFFF", size=10)
    c.fill = PatternFill("solid", fgColor=RED); c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); c.border = BD
ws.row_dimensions[H].height = 24
money = '#,##0" ₫";-#,##0" ₫";"-"'
for n, (pid, name, desc, price) in enumerate(items, 1):
    r = H + n; ws.row_dimensions[r].height = 62
    fill = PatternFill("solid", fgColor=CREAM if n % 2 == 0 else "FFFFFF")
    ws.cell(r, 1, n); ws.cell(r, 3, f"{name}\n{desc}")
    pc = ws.cell(r, 4, price if price else "Liên hệ")
    ws.cell(r, 6, f'=IF(AND(ISNUMBER(D{r}),ISNUMBER(E{r})),D{r}*E{r},"")')
    for col in range(1, 7):
        c = ws.cell(r, col); c.border = BD; c.fill = fill; c.font = F(size=10)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.cell(r, 3).alignment = Alignment(vertical="center", wrap_text=True, indent=1)
    from openpyxl.cell.rich_text import CellRichText, TextBlock
    from openpyxl.cell.text import InlineFont
    ws.cell(r, 3).value = CellRichText(TextBlock(InlineFont(rFont="Arial", b=True, sz=11), name + "\n"),
                                      TextBlock(InlineFont(rFont="Arial", sz=9, color="666666"), desc))
    pc.number_format = money; pc.font = F(bold=True, size=11, color=RED if price else "B26B00", italic=not price)
    pc.alignment = Alignment(horizontal="right", vertical="center")
    ws.cell(r, 5).fill = PatternFill("solid", fgColor="FFF59D"); ws.cell(r, 5).font = F(size=11, color="0000FF")
    ws.cell(r, 6).number_format = money; ws.cell(r, 6).font = F(bold=True, size=10)
    ws.cell(r, 6).alignment = Alignment(horizontal="right", vertical="center")
    f = glob.glob(f"{IMG}/{pid}.*")
    if f:
        x = prep(f[0], (88, 76), pid); ws.add_image(x, f"B{r}")
        from openpyxl.drawing.spreadsheet_drawing import OneCellAnchor, AnchorMarker
        from openpyxl.drawing.xdr import XDRPositiveSize2D
        from openpyxl.utils.units import pixels_to_EMU
        offx = (98 - x.width) / 2; offy = (82 - x.height) / 2
        from openpyxl.drawing.spreadsheet_drawing import TwoCellAnchor
        ox, oy = int(max(offx, 2)), int(max(offy, 2))
        x.anchor = TwoCellAnchor(editAs="oneCell",
            _from=AnchorMarker(col=1, colOff=pixels_to_EMU(ox), row=r-1, rowOff=pixels_to_EMU(oy)),
            to=AnchorMarker(col=1, colOff=pixels_to_EMU(ox+int(x.width)), row=r-1, rowOff=pixels_to_EMU(oy+int(x.height))))
    else:
        ws.cell(r, 2, "—")
ws.cell(H+2, 4).comment = Comment("Sản phẩm chưa có trên ruoungoaicucminh.com. Giá và ảnh tham khảo từ winecity.vn (15/12/2026) – kiểm tra lại trước khi gửi.", "Báo giá")
last = H + len(items); T = last + 1
ws.merge_cells(f"A{T}:E{T}"); ws[f"A{T}"] = "TỔNG CỘNG"
ws[f"F{T}"] = f"=SUM(F{H+1}:F{last})"; ws[f"F{T}"].number_format = money
for col in range(1, 7):
    c = ws.cell(T, col); c.border = BD; c.fill = PatternFill("solid", fgColor=GOLD)
    c.font = F(bold=True, size=11, color=RED); c.alignment = Alignment(horizontal="right" if col > 1 else "center", vertical="center")
ws.row_dimensions[T].height = 24

notes = ["Ghi chú:",
 "• Đơn giá áp dụng ngày 15/12/2026. Đơn số lượng lớn có giá sỉ, vui lòng liên hệ để được báo giá tốt nhất.",
 "• Hàng chính hãng, có xuất hóa đơn đầy đủ. Giao nhanh tại Đà Nẵng, giao hàng toàn quốc.",
 "• Mở cửa 7:00 – 22:00 mỗi ngày. Ngoài giờ, liên hệ Hotline/Zalo để được hỗ trợ.",
 "• Cách dùng: nhập số lượng vào cột \"Số lượng\" (ô vàng), cột Thành tiền và Tổng cộng tự tính. Có thể sửa trực tiếp đơn giá ở cột D.",
 "",
 "Không bán rượu cho người dưới 18 tuổi · Đã uống rượu bia, không lái xe"]
for i, t in enumerate(notes):
    r = T + 2 + i; ws.merge_cells(f"A{r}:F{r}"); c = ws[f"A{r}"]; c.value = t
    c.font = F(size=9 if i else 10, bold=(i == 0), color=RED if i == 0 else ("777777" if i == len(notes)-1 else "222222"),
               italic=(i == 4))
    c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="center" if i == len(notes)-1 else "left")
    ws.row_dimensions[r].height = 26 if len(t) > 95 else 15

ws.print_area = f"A1:F{T+2+len(notes)-1}"
ws.page_setup.paperSize = ws.PAPERSIZE_A4; ws.page_setup.orientation = "portrait"
ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.page_margins.left = ws.page_margins.right = 0.4; ws.page_margins.top = ws.page_margins.bottom = 0.4
ws.print_options.horizontalCentered = True
wb.save(OUT)
