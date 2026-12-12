# GitHub setup — step by step

## 1. Create the repository
* Name: `resveratrol-hazop-pilot-plant`  ·  Visibility: **Public**  ·  do **not** tick "Add README / .gitignore / licence" (they already exist locally).
* **About → description (paste):**
  `Desktop HAZOP, PFD/P&IDs, LOPA and flammable-solvent consequence screening of a 100 kg/day resveratrol-from-grape-pomace pilot plant (Excel + Python).`
* **Topics (paste):** `hazop` `process-safety` `chemical-engineering` `pfd` `pid` `lopa` `risk-assessment` `consequence-modelling` `scale-up` `resveratrol` `grape-pomace` `python` `excel`
* **Settings → General → Social preview:** upload `docs/images/social_preview.png` (1280 × 640).

## 2. Push the code (with a readable history)
```bash
cd resveratrol-hazop-pilot-plant
git init -b main
git add diagrams/pfd diagrams/pid diagrams/*.pdf scripts/pidlib.py scripts/draw_pfd.py scripts/draw_pid.py scripts/draw_pid2.py scripts/design_basis.py
git commit -m "Add PFD and 7 P&IDs for the 100 kg/day resveratrol pilot plant"
git add hazop scripts/hazop_data.py scripts/build_workbook.py
git commit -m "Add HAZOP workbook: 11 nodes, 92 deviations, 83 actions, live risk formulas"
git add consequence figures scripts/make_figures.py
git commit -m "Add LOPA, consequence screening model, risk and scale-up figures"
git add docs scripts README.md LICENSE CITATION.cff requirements.txt .gitignore .gitattributes
git commit -m "Add documentation, README walkthrough and reproducibility scripts"
git remote add origin https://github.com/<your-username>/resveratrol-hazop-pilot-plant.git
git push -u origin main
```
(GitHub CLI alternative: `gh repo create resveratrol-hazop-pilot-plant --public --source . --push`)

## 3. Release
`git tag -a v1.0.0 -m "HAZOP study v1.0.0 (desktop, conceptual Rev A)" && git push origin v1.0.0`, then *Releases → Draft a new release* from the tag and attach `Resveratrol_Pilot_Plant_HAZOP_Workbook.xlsx` and `diagrams/Resveratrol_PFD_PID_Set_Blueprint.pdf`.

## 4. Checks before you share the link
- [ ] Open the repo on a phone: README images load, tables are readable.
- [ ] Click every link in the "How to read this repository" table.
- [ ] Download the `.xlsx`, open it, confirm formulas calculate (Risk_Matrix counts, Summary charts).
- [ ] **ALOHA:** either run the scenarios in `consequence/aloha_input_sheet.md` and fill the results, *or* keep the wording "consequence screening" everywhere (README already says ALOHA is pending). Do not describe it as an ALOHA study until it is.
- [ ] Replace `<your-username>` in `CITATION.cff` and the clone URL.
- [ ] Pin the repository on your GitHub profile; use the repo root URL on your CV.
