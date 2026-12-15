# Tạo bảng báo giá HTML -> PDF/PNG (giá lấy từ ruoungoaicucminh.com ngày 15/12/2026)
import base64, io, sys
from PIL import Image
IMG = sys.argv[1]; OUT = sys.argv[2]
items = [
 ("1671","La Chèvre d’Or Brandy XO – Dê Vàng","Brandy XO · Rượu linh vật",3500000),
 ("XR21","Johnnie Walker XR 21 Năm – Hộp quà Tết 2027","Blended Scotch Whisky · Hộp quà Tết 2027",None),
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
def b64(path, size):
    im = Image.open(path).convert("RGB")
    from PIL import ImageChops
    bg = Image.new("RGB", im.size, (255,255,255))
    bb = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    if bb and "logo" not in path: im = im.crop(bb)
    im.thumbnail(size)
    bio = io.BytesIO(); im.save(bio, "JPEG", quality=88)
    return "data:image/jpeg;base64," + base64.b64encode(bio.getvalue()).decode()
import glob
def img(i):
    f = glob.glob(f"{IMG}/{i}.*")
    return f'<img src="{b64(f[0],(240,320))}">' if f else '<div class="noimg">—</div>'
vnd = lambda v: f"{v:,.0f}".replace(",", ".") + " ₫"
rows = "".join(f"""<tr><td class=c>{n}</td><td class=im>{img(i)}</td>
<td><div class=nm>{name}</div><div class=ds>{d}</div></td>
<td class=pr>{vnd(p) if p else '<span class=lh>Liên hệ</span>'}</td></tr>"""
  for n,(i,name,d,p) in enumerate(items,1))
logo = b64(f"{IMG}/logo-lon.png",(600,400))
html = f"""<!DOCTYPE html><html lang=vi><head><meta charset=utf-8><style>
@page {{ size: A4; margin: 0 }}
* {{ box-sizing: border-box }}
body {{ margin:0; font-family: 'Noto Serif','DejaVu Serif',serif; color:#222; background:#fff }}
.page {{ width:210mm; height:296mm; overflow:hidden; padding:8mm 11mm 6mm; display:flex; flex-direction:column }}
.hd {{ display:flex; align-items:center; gap:14px; background:#0d0d0d; color:#e9cf8a; border-radius:6px; padding:6px 14px }}
.hd img {{ height:66px }}
.hd .info {{ font-family:'Noto Sans','DejaVu Sans',sans-serif; font-size:11px; line-height:1.5; color:#eee }}
.hd .info b {{ color:#e9cf8a }}
h1 {{ text-align:center; font-size:26px; letter-spacing:3px; color:#8a1c1c; margin:10px 0 2px }}
.sub {{ text-align:center; font-size:13px; color:#555; margin-bottom:4px; font-family:'Noto Sans','DejaVu Sans',sans-serif }}
.to {{ display:flex; justify-content:space-between; font-size:14px; margin:4px 2px 6px; font-family:'Noto Sans','DejaVu Sans',sans-serif }}
table {{ width:100%; border-collapse:collapse; font-family:'Noto Sans','DejaVu Sans',sans-serif }}
th {{ background:#8a1c1c; color:#fff; font-size:12.5px; padding:5px 6px; border:1px solid #8a1c1c }}
td {{ border:1px solid #d9c9a3; padding:2px 8px; font-size:13px; vertical-align:middle }}
tr:nth-child(even) td {{ background:#fbf7ee }}
td.c {{ text-align:center; width:9mm }}
td.im {{ width:24mm; text-align:center; padding:3px }}
td.im img {{ height:15mm; max-width:23mm; object-fit:contain; display:block; margin:auto }}
.nm {{ font-weight:700; font-size:14px }}
.ds {{ color:#666; font-size:11.5px; margin-top:2px }}
td.pr {{ text-align:right; font-weight:700; color:#8a1c1c; font-size:15px; width:36mm; white-space:nowrap }}
.lh {{ color:#b26b00; font-style:italic }}
.notes {{ font-family:'Noto Sans','DejaVu Sans',sans-serif; font-size:11.5px; margin-top:7px; line-height:1.5 }}
.notes b {{ color:#8a1c1c }}
.sign {{ display:flex; justify-content:flex-end; margin-top:2px; font-family:'Noto Sans','DejaVu Sans',sans-serif; font-size:13px; text-align:center }}
.ft {{ margin-top:auto; text-align:center; font-size:10.5px; color:#777; border-top:1px solid #d9c9a3; padding-top:5px; font-family:'Noto Sans','DejaVu Sans',sans-serif }}
</style></head><body><div class=page>
<div class=hd><img src="{logo}"><div class=info>
<b>CÚC MINH KHÔI WINE &amp; SPIRITS</b> · HKD Cúc Minh Khôi · ĐKKD: 049090025682<br>
CN1: 62 Huỳnh Thúc Kháng, P. Tam Kỳ, TP. Đà Nẵng<br>
CN2: 12 Nguyễn Biểu, P. An Khê, TP. Đà Nẵng<br>
Hotline/Zalo: <b>0359 230 390</b> · Hotline 2: <b>0909 617 728</b><br>
Email: ruoucucminh@gmail.com · Website: ruoungoaicucminh.com</div></div>
<h1>BẢNG BÁO GIÁ</h1>
<div class=sub>Rượu ngoại chính hãng &amp; hộp quà Tết 2027</div>
<div class=to><div>Kính gửi: <b>HALA MART</b></div><div>Đà Nẵng, ngày 15 tháng 12 năm 2026</div></div>
<table><tr><th>STT</th><th>Hình ảnh</th><th>Tên sản phẩm</th><th>Đơn giá (VNĐ)</th></tr>{rows}</table>
<div class=notes>
<b>Ghi chú:</b><br>
• Đơn giá theo giá niêm yết trên website ruoungoaicucminh.com ngày 15/12/2026. Đơn số lượng lớn có giá sỉ, vui lòng liên hệ để được báo giá tốt nhất.<br>
• Hàng chính hãng, có xuất hóa đơn đầy đủ. Giao nhanh tại Đà Nẵng, giao hàng toàn quốc.<br>
• Mở cửa 7:00 – 22:00 mỗi ngày. Ngoài giờ, liên hệ Hotline/Zalo để được hỗ trợ.
</div>
<div class=ft>Không bán rượu cho người dưới 18 tuổi · Đã uống rượu bia, không lái xe</div>
</div></body></html>"""
open(f"{OUT}.html","w").write(html)
