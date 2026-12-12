"""Render the workbook sheets to PNG (LibreOffice -> PDF -> pdftoppm) for the README. Needs soffice + poppler."""
import os, subprocess, shutil
from openpyxl import load_workbook
from PIL import Image, ImageChops
ROOT = os.path.join(os.path.dirname(__file__), "..")
SRC = os.path.join(ROOT, "hazop", "Resveratrol_Pilot_Plant_HAZOP_Workbook.xlsx")
OUT = os.path.join(ROOT, "docs", "images", "excel"); os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/xl_render"; shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)

def trim(im, pad=12):
    bg = Image.new(im.mode, im.size, (255, 255, 255)); b = ImageChops.difference(im, bg).getbbox()
    return im.crop((max(0, b[0] - pad), max(0, b[1] - pad), min(im.width, b[2] + pad), min(im.height, b[3] + pad)))

def setup(ws):
    ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = 8
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.page_margins.left = ws.page_margins.right = 0.3

def to_png(xlsx, name, page, dpi):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", TMP, xlsx], capture_output=True, timeout=240)
    base = os.path.splitext(os.path.basename(xlsx))[0]
    subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(page), "-l", str(page), "-png", "-singlefile", f"{TMP}/{base}.pdf", f"{TMP}/{name}"], check=True)
    trim(Image.open(f"{TMP}/{name}.png").convert("RGB")).save(f"{OUT}/{name}.png")

# whole-workbook pages (non-worksheet sheets)
wb = load_workbook(SRC, data_only=True)
for ws in wb.worksheets: setup(ws)
wb.save(f"{TMP}/all.xlsx")
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", TMP, f"{TMP}/all.xlsx"], capture_output=True, timeout=240)
pages = {1: "excel_01_README", 2: "excel_02_Design_Basis", 3: "excel_02b_Design_Basis_cont", 4: "excel_03_Nodes", 7: "excel_05_Risk_Matrix",
         8: "excel_06_Summary", 9: "excel_07_Action_Register", 11: "excel_08_LOPA", 12: "excel_09_SIF_List", 13: "excel_10_Equipment", 14: "excel_11_Consequence"}
for p, n in pages.items():
    subprocess.run(["pdftoppm", "-r", "120", "-f", str(p), "-l", str(p), "-png", "-singlefile", f"{TMP}/all.pdf", f"{TMP}/{n}"], check=True)
    trim(Image.open(f"{TMP}/{n}.png").convert("RGB")).save(f"{OUT}/{n}.png")
# HAZOP worksheet by node group
groups = [("excel_04a_Worksheet_N1_N2", ["N1", "N2"]), ("excel_04b_Worksheet_N3_N4", ["N3", "N4"]), ("excel_04c_Worksheet_N5_N6", ["N5", "N6"]),
          ("excel_04d_Worksheet_N7_N8", ["N7", "N8"]), ("excel_04e_Worksheet_N9_N10_N11", ["N9", "N10", "N11"])]
for name, nodes in groups:
    w = load_workbook(SRC, data_only=True)
    for s in list(w.sheetnames):
        if s != "HAZOP_Worksheet": del w[s]
    ws = w["HAZOP_Worksheet"]
    for r in range(ws.max_row, 1, -1):
        if ws.cell(r, 2).value not in nodes: ws.delete_rows(r)
    ws.auto_filter.ref = None; setup(ws)
    f = f"{TMP}/{name}.xlsx"; w.save(f); to_png(f, name, 1, 200)
print("excel images done")
