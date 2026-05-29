"""
ACCA F2 Study Dashboard - Excel Generator
Uses only Python standard library to create a valid XLSX file
XLSX format = ZIP archive containing XML files
"""
import zipfile
import os
from xml.etree.ElementTree import Element, SubElement, tostring

def make_xlsx(filepath, sheets_data):
    """Create an XLSX file from sheets_data: list of (name, rows)"""
    
    with zipfile.ZipFile(filepath, 'w', zipfile.ZIP_DEFLATED) as zf:
        # [Content_Types].xml
        ct = Element('Types', xmlns='http://schemas.openxmlformats.org/package/2006/content-types')
        SubElement(ct, 'Default', Extension='rels', ContentType='application/vnd.openxmlformats-package.relationships+xml')
        SubElement(ct, 'Default', Extension='xml', ContentType='application/xml')
        SubElement(ct, 'Override', PartName='/xl/workbook.xml', 
                   ContentType='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml')
        SubElement(ct, 'Override', PartName='/xl/styles.xml',
                   ContentType='application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml')
        SubElement(ct, 'Override', PartName='/xl/sharedStrings.xml',
                   ContentType='application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml')
        for i in range(len(sheets_data)):
            SubElement(ct, 'Override', PartName=f'/xl/worksheets/sheet{i+1}.xml',
                       ContentType='application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml')
        zf.writestr('[Content_Types].xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + 
                    tostring(ct, encoding='unicode'))

        # _rels/.rels
        rels = Element('Relationships', xmlns='http://schemas.openxmlformats.org/package/2006/relationships')
        SubElement(rels, 'Relationship', Id='rId1', Type='http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument', Target='xl/workbook.xml')
        zf.writestr('_rels/.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + 
                    tostring(rels, encoding='unicode'))

        # xl/_rels/workbook.xml.rels
        wb_rels = Element('Relationships', xmlns='http://schemas.openxmlformats.org/package/2006/relationships')
        for i in range(len(sheets_data)):
            SubElement(wb_rels, 'Relationship', Id=f'rId{i+1}', 
                       Type='http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet',
                       Target=f'worksheets/sheet{i+1}.xml')
        SubElement(wb_rels, 'Relationship', Id=f'rId{len(sheets_data)+1}',
                   Type='http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles', Target='styles.xml')
        SubElement(wb_rels, 'Relationship', Id=f'rId{len(sheets_data)+2}',
                   Type='http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings', Target='sharedStrings.xml')
        zf.writestr('xl/_rels/workbook.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + 
                    tostring(wb_rels, encoding='unicode'))

        # Collect all strings
        all_strings = []
        string_map = {}
        for name, rows in sheets_data:
            for row in rows:
                for cell in row:
                    s = str(cell) if cell is not None else ''
                    if s and s not in string_map:
                        string_map[s] = len(all_strings)
                        all_strings.append(s)

        # xl/sharedStrings.xml
        ns = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
        sst = Element('sst', xmlns=ns, count=str(len(all_strings)), uniqueCount=str(len(all_strings)))
        for s in all_strings:
            si = SubElement(sst, 'si')
            t = SubElement(si, 't')
            t.text = s
        zf.writestr('xl/sharedStrings.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + 
                    tostring(sst, encoding='unicode'))

        # xl/styles.xml (minimal)
        styles_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<fonts count="3">
<font><sz val="10"/><name val="Calibri"/></font>
<font><b/><sz val="11"/><name val="Calibri"/></font>
<font><b/><sz val="14"/><name val="Calibri"/><color rgb="FF4F46E5"/></font>
</fonts>
<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>
<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
<cellXfs count="3">
<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
<xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/>
<xf numFmtId="0" fontId="2" fillId="0" borderId="0" xfId="0" applyFont="1"/>
</cellXfs>
</styleSheet>'''
        zf.writestr('xl/styles.xml', styles_xml)

        # xl/workbook.xml
        wb = Element('workbook', xmlns=ns, 
                     **{'xmlns:r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'})
        sheets_el = SubElement(wb, 'sheets')
        for i, (name, _) in enumerate(sheets_data):
            SubElement(sheets_el, 'sheet', name=name, sheetId=str(i+1), **{'r:id': f'rId{i+1}'})
        zf.writestr('xl/workbook.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + 
                    tostring(wb, encoding='unicode'))

        # Worksheets
        for idx, (name, rows) in enumerate(sheets_data):
            ws = Element('worksheet', xmlns=ns)
            sd = SubElement(ws, 'sheetData')
            for r_idx, row in enumerate(rows, 1):
                r_el = SubElement(sd, 'row', r=str(r_idx))
                for c_idx, cell in enumerate(row):
                    col_letter = get_col_letter(c_idx + 1)
                    ref = f'{col_letter}{r_idx}'
                    s = str(cell) if cell is not None else ''
                    if s in string_map:
                        c_el = SubElement(r_el, 'c', r=ref, t='s')
                        v_el = SubElement(c_el, 'v')
                        v_el.text = str(string_map[s])
            zf.writestr(f'xl/worksheets/sheet{idx+1}.xml', 
                        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + 
                        tostring(ws, encoding='unicode'))

def get_col_letter(n):
    result = ''
    while n > 0:
        n, remainder = divmod(n - 1, 26)
        result = chr(65 + remainder) + result
    return result


# ===== SYLLABUS DATA =====
sections = [
    ('A', 'Boshqaruv hisobining mohiyati va maqsadi', 'The Nature and Purpose of Management Accounting', '5%'),
    ('B', 'Xarajatlarni hisoblash', 'Cost Accounting', '30%'),
    ('C', 'Rejalashtirish va byudjetlashtirish', 'Budgeting', '15%'),
    ('D', 'Standart xarajatlar va nazorat', 'Standard Costing and Control', '15%'),
    ('E', 'Samaradorlikni baholash', 'Performance Measurement', '20%'),
]

chapters = [
    (1, 'A', 'Boshqaruv hisobi asoslari', 'Accounting for Management', [
        'Moliyaviy va boshqaruv hisobi farqlari', 'Boshqaruv hisobining maqsadi',
        'Xarajat markazi, foyda markazi, investitsiya markazi', "Ma'lumot va axborot tushunchalari",
        'Boshqaruv hisobchisining roli']),
    (2, 'B', "Ma'lumot manbalari", 'Sources of Data', [
        "Birlamchi va ikkilamchi ma'lumotlar", 'Namuna olish usullari (Sampling)',
        "Ma'lumot to'plash usullari", 'Big data tushunchasi']),
    (3, 'B', 'Axborotni taqdim etish', 'Presenting Information', [
        'Jadvallar va grafiklar', 'Diagrammalar turlari', 'Spreadsheetlar bilan ishlash', 'Indeks raqamlar']),
    (4, 'B', 'Xarajatlar tasnifi', 'Cost Classification', [
        "Xarajat turlari: to'g'ridan-to'g'ri va bilvosita", "O'zgaruvchan va doimiy xarajatlar",
        'Ishlab chiqarish va davriy xarajatlar', 'Xarajat xulq-atvori (Cost behaviour)', 'High-low method']),
    (5, 'B', 'Materiallar hisobi', 'Accounting for Materials', [
        'Inventar nazorati tizimlari', 'EOQ (Economic Order Quantity)', 'Qayta buyurtma darajasi',
        'FIFO, LIFO, AVCO usullari', 'Materiallar sarfi hisobi']),
    (6, 'B', 'Mehnat xarajatlari hisobi', 'Accounting for Labour', [
        "To'g'ridan-to'g'ri va bilvosita mehnat", "Ish haqi hisoblash usullari",
        "Vaqtga asoslangan to'lov", "Parcha ishga to'lov", 'Bonus tizimlari', 'Mehnat samaradorligi va aylanma']),
    (7, 'B', 'Ustama xarajatlar', 'Accounting for Overheads', [
        'Ustama xarajatlarni taqsimlash', 'Allocation va apportionment', 'Qayta taqsimlash usullari',
        'Absorption rate hisoblash', 'Over va under absorption', 'Activity-Based Costing (ABC)']),
    (8, 'B', 'Absorption va Marginal Costing', 'Absorption and Marginal Costing', [
        "To'liq tannarx usuli (Absorption)", 'Marjinal tannarx usuli (Marginal)',
        'Foyda farqlari tushuntirish', "Zaxira o'zgarishi ta'siri", "Qaror qabul qilishda qo'llanishi"]),
    (9, 'B', 'Buyurtma, partiya va jarayon hisobi', 'Job, Batch and Process Costing', [
        'Job costing - buyurtma hisobi', 'Batch costing - partiya hisobi',
        'Process costing - jarayon hisobi', 'Normal va abnormal loss',
        'Ekvivalent birliklar', "Qo'shimcha mahsulot (by-product)", 'Birgalikdagi mahsulotlar (joint products)']),
    (10, 'B', "Xizmat ko'rsatish hisobi", 'Service and Operation Costing', [
        'Xizmat tannarxi xususiyatlari', 'Xizmat sohasi xarajat birliklari',
        'Transport xarajatlari', 'Mehmonxona xarajatlari']),
    (11, 'B', 'Muqobil xarajat usullari', 'Alternative Costing Principles', [
        'Life cycle costing', 'Target costing', 'Throughput accounting', 'Environmental costing']),
    (12, 'C', 'Statistik usullar', 'Statistical Techniques', [
        'Korrelyatsiya va regressiya', 'Trend tahlili', 'Time series analysis',
        "Mavsumiy o'zgarishlar", 'Prognozlash usullari', 'Index numbers']),
    (13, 'C', 'Byudjetlashtirish', 'Budgeting', [
        'Byudjet maqsadlari', 'Byudjet turlari (fixed, flexible, zero-based)',
        'Asosiy byudjet omili (principal budget factor)', 'Byudjet tayyorlash tartibi',
        'Naqd pul byudjeti', 'Incremental va zero-based budgeting', 'Rolling budgets', 'Behavioural aspects']),
    (14, 'C', 'Kapital byudjetlashtirish', 'Capital Budgeting', [
        'Investitsiya loyihalarini baholash', 'Payback period', 'ARR (Accounting Rate of Return)',
        'NPV (Net Present Value)', 'IRR (Internal Rate of Return)', 'Pulning vaqt qiymati']),
    (15, 'D', "Standart xarajatlar va og'ishlar tahlili", 'Standard Costing and Variance Analysis', [
        'Standart xarajat tushunchasi', "Material og'ishlari (price & usage)",
        "Mehnat og'ishlari (rate & efficiency)", "O'zgaruvchan ustama og'ishlari",
        "Doimiy ustama og'ishlari", "Sotuv og'ishlari", "Og'ishlarni tushuntirish", 'Operating statement']),
    (16, 'E', "Samaradorlik o'lchash usullari", 'Performance Measurement Techniques', [
        "Moliyaviy samaradorlik ko'rsatkichlari", 'Rentabellik koeffitsientlari',
        'Likvidlik koeffitsientlari', 'Samaradorlik koeffitsientlari',
        "Nomoliyaviy ko'rsatkichlar", 'Balanced Scorecard', 'Benchmarking']),
    (17, 'E', 'Maxsus holatlarda samaradorlik', 'Performance Measurement in Specific Situations', [
        'Xizmat sektorida samaradorlik', 'Notijorat tashkilotlarda samaradorlik',
        'Transfer narxlash (Transfer pricing)', 'Divisional performance',
        'ROI va RI', "Funksiyalararo samaradorlik"]),
]


# ===== BUILD SHEETS =====

# --- Sheet 1: Dashboard ---
sheet1_rows = []
sheet1_rows.append(['ACCA F2 / MA - Management Accounting - Study Progress Dashboard', '', '', '', '', '', '', ''])
sheet1_rows.append([])
sheet1_rows.append(["Bo'lim", "Nomi (UZ)", "Nomi (EN)", "Vazn %", "Boblar soni", "Mavzular soni", "O'tildi (✓ yozing)", "Progress %"])

for sid, sname, sname_en, weight in sections:
    sec_chs = [c for c in chapters if c[1] == sid]
    total_topics = sum(len(c[4]) for c in sec_chs)
    sheet1_rows.append([sid, sname, sname_en, weight, str(len(sec_chs)), str(total_topics), '', ''])

sheet1_rows.append([])
sheet1_rows.append(['UMUMIY STATISTIKA', '', '', '', '', '', '', ''])
total_topics = sum(len(c[4]) for c in chapters)
sheet1_rows.append(['Jami boblar:', '17', '', '', '', '', '', ''])
sheet1_rows.append(['Jami mavzular:', str(total_topics), '', '', '', '', '', ''])
sheet1_rows.append(['Imtihon formati:', 'CBE - Computer Based Exam', '', '', '', '', '', ''])
sheet1_rows.append(['Savollar soni:', '35 savollik 2 soat', '', '', '', '', '', ''])
sheet1_rows.append(["O'tish balli:", '50%', '', '', '', '', '', ''])
sheet1_rows.append(["Tavsiya etilgan o'qish:", '200 soat', '', '', '', '', '', ''])
sheet1_rows.append([])
sheet1_rows.append(['IMTIHON SANASI:', '____/____/________', '', 'QOLGAN KUNLAR:', '', '', '', ''])


# --- Sheet 2: Boblar va Mavzular (Progress Tracker) ---
sheet2_rows = []
sheet2_rows.append(['ACCA F2 - Barcha Boblar va Mavzular (Progress Tracker)', '', '', '', '', ''])
sheet2_rows.append([])
sheet2_rows.append(["Bob #", "Bo'lim", "Bob nomi (UZ)", "Bob nomi (EN)", "Mavzu", "Status (✓ qo'ying)"])

for ch_id, sec, title_uz, title_en, topics in chapters:
    for topic in topics:
        sheet2_rows.append([str(ch_id), sec, title_uz, title_en, topic, ''])


# --- Sheet 3: Haftalik Reja ---
sheet3_rows = []
sheet3_rows.append(["Haftalik O'qish Rejasi", '', '', '', '', '', '', ''])
sheet3_rows.append([])
sheet3_rows.append(["Hafta #", "Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"])

for w in range(1, 13):
    sheet3_rows.append([f"Hafta {w}", '', '', '', '', '', '', ''])

sheet3_rows.append([])
sheet3_rows.append(['TAVSIYA ETILGAN REJA:', '', '', '', '', '', '', ''])
suggested = [
    "Hafta 1-2: Bob 1-4 (Bo'lim A + B boshi)",
    "Hafta 3-4: Bob 5-8 (Materiallar, Mehnat, Overheads, Absorption/Marginal)",
    "Hafta 5-6: Bob 9-11 (Process costing, Service costing, Alternative methods)",
    "Hafta 7-8: Bob 12-14 (Statistika, Byudjet, Kapital byudjet)",
    "Hafta 9-10: Bob 15 (Standart xarajatlar - muhim bo'lim!)",
    "Hafta 11: Bob 16-17 (Performance measurement)",
    "Hafta 12: TAKRORLASH + MOCK EXAM",
]
for s in suggested:
    sheet3_rows.append([s, '', '', '', '', '', '', ''])


# --- Sheet 4: Muhim Formulalar ---
sheet4_rows = []
sheet4_rows.append(['ACCA F2 - Muhim Formulalar va Eslatmalar', '', '', ''])
sheet4_rows.append([])
sheet4_rows.append(["#", "Mavzu", "Formula / Tushuncha", "Eslatma"])

formulas = [
    ("EOQ", "EOQ = sqrt(2CoD / Ch)", "Co=buyurtma xarajati, D=talab, Ch=saqlash xarajati"),
    ("High-Low Method", "Variable cost/unit = (Highest cost - Lowest cost) / (Highest - Lowest activity)", "Doimiy va o'zgaruvchan xarajatlarni ajratish"),
    ("Absorption Rate", "OAR = Budgeted overheads / Budgeted activity level", "Soat yoki birlik asosida"),
    ("Breakeven Point", "BEP = Fixed Costs / Contribution per unit", "Contribution = SP - VC"),
    ("Margin of Safety", "MoS = (Budgeted sales - BEP) / Budgeted sales x 100%", "Xavfsizlik chegarasi"),
    ("C/S Ratio", "C/S ratio = Contribution / Sales x 100%", "Contribution-to-sales nisbati"),
    ("Target Profit", "Units = (Fixed costs + Target profit) / Contribution per unit", "Maqsadli foyda uchun"),
    ("NPV", "NPV = Sum[Cash flow x Discount factor] - Initial investment", "NPV > 0 qabul qilinadi"),
    ("IRR", "IRR: NPV = 0 bo'ladigan diskont stavkasi", "IRR > required rate bo'lsa qabul"),
    ("ARR", "ARR = Average annual profit / Average investment x 100%", "Average inv = (Initial+Residual)/2"),
    ("Payback", "Payback = Years before recovery + (Remaining / Next year CF)", "Tezroq qaytsa yaxshi"),
    ("Material Price Variance", "MPV = (Std price - Actual price) x Actual qty", "F=Favourable, A=Adverse"),
    ("Material Usage Variance", "MUV = (Std qty - Actual qty) x Std price", "Standart miqdorga nisbatan"),
    ("Labour Rate Variance", "LRV = (Std rate - Actual rate) x Actual hours", "Ish haqi og'ishi"),
    ("Labour Efficiency Variance", "LEV = (Std hours - Actual hours) x Std rate", "Samaradorlik og'ishi"),
    ("Fixed OH Volume Variance", "= (Actual production - Budgeted) x Std FOH rate", "Hajm og'ishi"),
    ("Sales Price Variance", "SPV = (Actual price - Std price) x Actual qty sold", "Sotuv narxi og'ishi"),
    ("Sales Volume Variance", "SVV = (Actual qty - Budget qty) x Std profit/unit", "Sotuv hajmi og'ishi"),
    ("ROI", "ROI = Controllable profit / Capital employed x 100%", "Investitsiya rentabelligi"),
    ("RI", "RI = Controllable profit - (Capital employed x Cost of capital)", "Qoldiq daromad"),
    ("Equivalent Units", "EU = Completed units + (WIP x % completion)", "Process costing uchun"),
    ("FIFO valuation", "Issue value = earliest purchase price first", "Birinchi kelgan - birinchi ketgan"),
    ("AVCO valuation", "Issue price = Weighted average of all stock", "O'rtacha narx usuli"),
    ("Reorder Level", "ROL = Maximum usage x Maximum lead time", "Qayta buyurtma nuqtasi"),
]

for i, (topic, formula, note) in enumerate(formulas, 1):
    sheet4_rows.append([str(i), topic, formula, note])


# --- Sheet 5: Mock Exam Tracker ---
sheet5_rows = []
sheet5_rows.append(['Mock Exam / Practice Test Natijalari', '', '', '', '', ''])
sheet5_rows.append([])
sheet5_rows.append(["#", "Sana", "Test turi", "Ball (%)", "Vaqt (min)", "Izoh"])

for i in range(1, 21):
    sheet5_rows.append([str(i), '', '', '', '', ''])

sheet5_rows.append([])
sheet5_rows.append(["MAQSAD: Har bir mock examda 50% dan yuqori!", '', '', '', '', ''])
sheet5_rows.append(["Imtihon formati: 35 savol, 2 soat, CBE", '', '', '', '', ''])
sheet5_rows.append(["Savollar: MCQ (Multiple Choice) + MTQ (Multi-Task Questions)", '', '', '', '', ''])

# --- Sheet 6: O'qish Vaqti ---
sheet6_rows = []
sheet6_rows.append(["Kunlik O'qish Vaqti Tracker", '', '', ''])
sheet6_rows.append([])
sheet6_rows.append(["Sana", "Bob #", "O'qilgan vaqt (soat)", "Eslatma"])

for i in range(60):
    sheet6_rows.append(['', '', '', ''])

sheet6_rows.append([])
sheet6_rows.append(["JAMI:", '', "=SUM formula qo'llang", ''])
sheet6_rows.append(["MAQSAD: Kuniga kamida 2 soat!", '', '', ''])


# ===== GENERATE FILE =====
sheets = [
    ("Dashboard", sheet1_rows),
    ("Boblar va Mavzular", sheet2_rows),
    ("Haftalik Reja", sheet3_rows),
    ("Muhim Formulalar", sheet4_rows),
    ("Mock Exam Tracker", sheet5_rows),
    ("O'qish Vaqti", sheet6_rows),
]

output_path = '/projects/sandbox/acca-f2-dashboard/ACCA_F2_Study_Dashboard.xlsx'
make_xlsx(output_path, sheets)

file_size = os.path.getsize(output_path)
print(f"✅ Excel fayl muvaffaqiyatli yaratildi!")
print(f"📁 Fayl: {output_path}")
print(f"📊 Hajmi: {file_size / 1024:.1f} KB")
print(f"📋 Sheetlar ({len(sheets)}):")
for name, rows in sheets:
    print(f"   - {name} ({len(rows)} qator)")
print(f"\n📌 Jami: 17 bob, {sum(len(c[4]) for c in chapters)} mavzu, 24 formula")
