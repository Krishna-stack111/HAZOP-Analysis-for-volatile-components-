#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
python3 draw_pfd.py
python3 draw_pid.py
python3 draw_pid2.py
python3 ../consequence/consequence_model.py
python3 make_figures.py
python3 build_workbook.py
python3 make_images.py
python3 make_excel_images.py   # needs LibreOffice + poppler
