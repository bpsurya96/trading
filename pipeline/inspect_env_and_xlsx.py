import glob
import os
import openpyxl
import ctranslate2

print("=== CTRANSLATE2 CUDA CHECK ===")
print("ctranslate2 version:", ctranslate2.__version__)
print("cuda device count:", ctranslate2.get_cuda_device_count())
if ctranslate2.get_cuda_device_count() > 0:
    print("supported cuda compute types:", ctranslate2.get_supported_compute_types("cuda"))

print("\n=== EXCEL WORKBOOKS INSPECTION ===")
base = "/home/bpsurya96/projects/Option_trading/lecture_videos"
xlsx_files = sorted(glob.glob(os.path.join(base, "*.xlsx")))
for path in xlsx_files:
    print(f"\n--- {os.path.basename(path)} ---")
    wb_val = openpyxl.load_workbook(path, data_only=True)
    wb_frm = openpyxl.load_workbook(path, data_only=False)
    for sheet in wb_val.sheetnames:
        ws_v = wb_val[sheet]
        ws_f = wb_frm[sheet]
        print(f"Sheet: {sheet} (rows={ws_v.max_row}, cols={ws_v.max_column})")
        for r in range(1, min(ws_v.max_row + 1, 60)):
            row_items = []
            for c in range(1, min(ws_v.max_column + 1, 20)):
                v = ws_v.cell(r, c).value
                f = ws_f.cell(r, c).value
                if v is not None or f is not None:
                    coord = ws_v.cell(r, c).coordinate
                    if isinstance(f, str) and f.startswith("="):
                        row_items.append(f"{coord}={v!r} [formula: {f}]")
                    else:
                        row_items.append(f"{coord}={v!r}")
            if row_items:
                print(f"  Row {r:2d}: " + " | ".join(row_items))
