"""Xuất PDF nháp 5 slide, chỉ dùng số tổng hợp. Cần reportlab>=4,<5.
Chạy từ gốc repo: python work/export_present.py
Chỉ cập nhật bản cuối sau khi Lượng bàn giao triage và nhóm chốt quyết định.
"""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph,Table,TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor,white
import os
ROOT=Path(__file__).resolve().parents[1]
fontdir=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
# Có thể chỉ định font TrueType hỗ trợ tiếng Việt khi chạy ngoài Windows.
pdfmetrics.registerFont(TTFont('VN',os.environ.get('D28_FONT',str(fontdir/'arial.ttf'))))
pdfmetrics.registerFont(TTFont('VNB',os.environ.get('D28_FONT_BOLD',str(fontdir/'arialbd.ttf'))))
W,H=960,540
c=canvas.Canvas(str(ROOT/'ket-qua/present.pdf'),pagesize=(W,H))
c.setTitle('Top1IT - Day28 - Ban nhap cho T4 va xac nhan nhom')
c.setAuthor('Bui Van Thang - 2A202603150')
style=ParagraphStyle('body',fontName='VN',fontSize=18,leading=26,textColor=HexColor('#16324f'))
small=ParagraphStyle('small',parent=style,fontSize=13,leading=18)
def para(txt,x,y,width=860,st=style):
 p=Paragraph(txt,st); pw,ph=p.wrap(width,H);p.drawOn(c,x,y-ph);return y-ph

def page(num,title,subtitle):
 c.setFillColor(HexColor('#f5f7fb'));c.rect(0,0,W,H,fill=1,stroke=0)
 c.setFillColor(HexColor('#16324f'));c.rect(0,H-16,W,16,fill=1,stroke=0)
 c.setFont('VNB',13);c.drawString(44,498,'TOP1IT / DAY 28 / MÃ NHÓM 168')
 c.setFillColor(HexColor('#9b5c17'));c.setFont('VNB',11);c.drawRightString(916,498,'HỒ SƠ T6 - CHỜ NHÓM RÀ / NỘP')
 para(title,44,470,860,ParagraphStyle('title',parent=style,fontName='VNB',fontSize=29,leading=36))
 para(subtitle,44,420,860,small)
 c.setFillColor(HexColor('#52667d'));c.setFont('VN',10)
 c.drawString(44,20,'15/12/2026 | Bùi Văn Thắng - 2A202603150 | Không có ảnh hay số liệu từng hộp')
 c.drawRightString(916,20,f'{num}/5')
def table(rows,y,widths):
 data=[[Paragraph(str(x),small) for x in row] for row in rows]
 t=Table(data,colWidths=widths);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor('#dce7f3')),('ROWBACKGROUNDS',(0,1),(-1,-1),[white,HexColor('#edf2f7')]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
 _,h=t.wrap(870,H);assert y-h>55,(y,h);t.drawOn(c,44,y-h);return y-h
page(1,'Kiểm độc lập mức suy giảm của v2','Câu hỏi: bao nhiêu do mô hình, nhãn, cảm biến hoặc quy trình?')
y=para('5 sequence × 60 frame; 6.816 hộp nhãn; cùng dữ liệu cho v1/v2.',44,370)
y=para('BEV IoU ≥ 0,3 · khớp tham lam · không xét class · cộng tử số/mẫu số trước khi chia.',44,y-24)
y=para('Mẫu cố định 40/1.009 episode theo mã 168; mỗi người 8 episode và ≥5 phản biện. Sửa nhãn tối đa 30 thao tác dựa trên chứng cứ.',44,y-24)
para('Thành viên: Phạm Văn Hùng - 2A202603161; Nguyễn Đăng Khoa (nhóm trưởng) - 2A202603168; Lê Đức Lượng - 2A202603137; Trịnh Xuân Toàn - 2A202603121; Bùi Văn Thắng - 2A202603150.',44,140,860,small)
para('Nguồn: TEAM.md; ket-qua/sample40.json; ket-qua/metrics_repro.md.',44,65,860,small)
c.showPage()
page(2,'Recall giảm 3,59 điểm; IDSW tăng 45','Tái lập khớp công bố với giao thức mặc định; không lấy trung bình tỉ lệ sequence.')
y=table([['Chỉ số','v1','v2','Thay đổi'],['Recall','5683/6816 = 83,38%','5438/6816 = 79,78%','-3,59 điểm %'],['Precision','5683/5869 = 96,83%','5438/5673 = 95,86%','-0,97 điểm %'],['IDSW','49','94','+45 sự kiện'],['Frag','207','225','+18 sự kiện']],375,[140,255,255,220])
para('TP giảm ròng 245. IDSW dùng lần khớp gần nhất, kể cả có khoảng bỏ sót; Frag là số đoạn khớp trừ 1 trên mỗi track.',44,y-18,860,small)
para('Nguồn: ket-qua/metrics_repro.md; kiểm độc lập bằng evalkit.',44,65,860,small)
c.showPage()
page(3,'Class 5 tập trung phần lớn mức giảm','Giữ mã class; tên class 4/5 tạm quy ước, chưa có nguồn chính thức.')
y=table([['Lát / chỉ số','v1','v2'],['Class 5','441/522 = 84,5%','231/522 = 44,3%'],['Bỏ class 5','5242/6294 = 83,3%','5207/6294 = 82,7%'],['Dưới 8 điểm LiDAR','73/888 = 8,2%','71/888 = 8,0%'],['Recall trọng số','7231/8658 = 83,52%','6762/8658 = 78,10%']],375,[270,300,300])
para('Class 5 mất ròng 210/245 TP; 156/210 hộp mất có ≥30 điểm. Trọng số đề xuất: class 4–5 = 2, class 1–3 = 1, ưu tiên nhóm dễ bị tổn thương; cùng bộ trọng số cho hai bản. Theo bàn giao Khoa, giữ ánh xạ tạm và lý do ưu tiên này.',44,y-15,860,small)
para('Nguồn: ket-qua/slices.md; docs/class_reference.md. IDSW báo riêng ở slide 2.',44,65,860,small)
c.showPage()
page(4,'40 episode: 17 MDL, 10 LBL, 8 SNS, 5 PRC','Đúng mẫu 168, 40 ID duy nhất; evidence có số 40/40; giữ mã tạm và giới hạn lấy mẫu.')
y=table([['Nguyên nhân / phần kiểm','Kết quả / giới hạn'],['Mô hình (MDL)','17/40 = 42,5%'],['Nhãn (LBL)','10/40 = 25%; có mã tạm class chưa đủ chứng cứ sửa.'],['Cảm biến (SNS)','8/40 = 20%; giữ yếu tố chồng lấn khi chưa tách đủ.'],['Quy trình (PRC)','5/40 = 12,5%; gồm lệch frame cần sửa nguồn.'],['Sửa nhãn','29 thao tác: 10 xóa, 10 gộp, 4 tách, 5 sửa class; Toàn/Khoa kiểm 29/29 hợp lệ.']],375,[240,630])
para('Mẫu v2 ưu tiên loại lỗi; tỉ lệ episode không trực tiếp phân rã mức giảm recall. Ba ca thiếu nhãn nằm ngoài schema thêm hộp; một ca class giữ ngoài do thiếu chứng cứ.',44,y-14,860,small)
para('Nguồn: ket-qua/triage.json; work/2A202603121_fixes_rationale.md.',44,65,860,small)
c.showPage()
page(5,'Hold phát hành; Rework phần đã có lỗi','Theo góp ý Khoa: tách phạm vi phát hành và sửa lỗi; chưa tuyên bố đồng thuận tập thể.')
y=table([['Ưu tiên','Việc tiếp theo / điều kiện','Đầu mối đề xuất'],['P0 · Quy trình','Lệch frame seq03 f23–30: v1/v2 cùng 7/83 TP. Ảnh hưởng recall tuyệt đối; không tạo chênh TP giữa hai bản trong đoạn này.','Khoa + nguồn dữ liệu'],['P0 · Mô hình','Đo lại v1/v2 sau xác minh nhãn/đồng bộ; báo riêng class 5, IDSW, precision và Frag.','Hùng + đội mô hình'],['P1 · Nhãn/T4','Triage đã đủ 40/40, fixes 29/29 đã kiểm; rà các mã tạm, giữ mã class và lý do trọng số đã bàn giao.','Lượng, Toàn, Khoa'],['Chốt T6','Báo cáo/PDF đã cập nhật T4; nhóm rà và quyết định. Điểm coach, LMS và trình bày chưa xác nhận.','Thắng + cả nhóm']],375,[145,510,215])
para('Nguồn: ket-qua/decision.md; report/team/group_report.md. Ngưỡng đo lại là đề xuất, phải thống nhất trước khi đánh giá.',44,65,860,small)
c.save()
print('Exported ket-qua/present.pdf (5 pages, draft).')
