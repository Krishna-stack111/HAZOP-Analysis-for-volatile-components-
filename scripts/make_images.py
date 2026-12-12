"""Per-stage crops of the PFD, combined drawing PDF, and image renders of the Excel workbook sheets."""
import os, subprocess, shutil, glob, sys
from PIL import Image
ROOT = os.path.join(os.path.dirname(__file__), "..")
D = os.path.join(ROOT, "diagrams")
IMG = os.path.join(ROOT, "docs", "images")
os.makedirs(os.path.join(IMG, "stages"), exist_ok=True); os.makedirs(os.path.join(IMG, "excel"), exist_ok=True)

# ---- 1. per-node crops of the overall PFD (zones from draw_pfd.py; PNG scale 1.5)
zones = {"N1": (30, 90, 470, 300), "N2": (520, 90, 360, 300), "N3": (900, 90, 330, 300), "N4": (1250, 90, 450, 300), "N5": (1720, 90, 250, 300),
         "N6": (30, 440, 470, 330), "N7": (520, 440, 470, 330), "N8": (1010, 440, 470, 330), "N9": (1500, 440, 470, 330),
         "N10": (1010, 800, 470, 250), "N11": (30, 800, 960, 250)}
im = Image.open(os.path.join(D, "pfd", "PFD-001_overall_process_flow.png"))
sc = 1.5
for k, (x, y, w, h) in zones.items():
    pad = 12
    box = (int((x - pad) * sc), int((y - pad) * sc), int((x + w + pad) * sc), int((y + h + pad) * sc))
    im.crop(box).save(os.path.join(IMG, "stages", f"PFD_{k}.png"))

# ---- 2. combined PDF of all drawings
files = [os.path.join(D, "pfd", "PFD-001_overall_process_flow.png")] + sorted(glob.glob(os.path.join(D, "pid", "PID-0*.png")))
pages = [Image.open(f).convert("RGB") for f in files]
pages[0].save(os.path.join(D, "Resveratrol_PFD_PID_Set_Blueprint.pdf"), save_all=True, append_images=pages[1:], resolution=150)

# ---- 3. Excel sheets -> images via LibreOffice
from openpyxl import load_workbook
src = os.path.join(ROOT, "hazop", "Resveratrol_Pilot_Plant_HAZOP_Workbook.xlsx")
tmp = "/tmp/xl_render"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
subprocess.run(["python3", "/mnt/skills/public/xlsx/scripts/recalc.py", src, "90"], capture_output=True)
wb = load_workbook(src)
for ws in wb.worksheets:
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = 8  # A3
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.print_options.gridLines = False
    ws.page_margins.left = ws.page_margins.right = 0.3
    ws.page_margins.top = ws.page_margins.bottom = 0.3
    ws.print_title_rows = "1:1" if ws.title in ("HAZOP_Worksheet", "Action_Register") else None
wb.save(os.path.join(tmp, "wb.xlsx"))
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, os.path.join(tmp, "wb.xlsx")], capture_output=True, timeout=240)
subprocess.run(["pdftoppm", "-r", "110", "-png", os.path.join(tmp, "wb.pdf"), os.path.join(tmp, "pg")])
print(sorted(os.listdir(tmp)))
