import json
import sys
from datetime import date
from pathlib import Path

STATE_FILE = Path("docs/tracker-state.json")
EXCEL_FILE = Path("docs/project-tracker.xlsx")

STATUS_COLORS = {
    "Done": "C6EFCE",
    "In Progress": "FFEB9C",
    "In QA": "BDD7EE",
    "Blocked": "FFC7CE",
    "Not Started": "EDEDED",
}

def main() -> int:
    if not STATE_FILE.exists():
        print("ERROR: docs/tracker-state.json not found.")
        return 1

    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill
    except ImportError:
        print("ERROR: openpyxl is not installed. Run: pip install openpyxl")
        return 1

    data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    project = data.get("project", "Unnamed Project")
    wps = data.get("work_packages", [])

    total = len(wps)
    avg_pct = round(sum(int(w.get("percent_complete", 0)) for w in wps) / total, 1) if total else 0.0
    counts = {s: sum(1 for w in wps if w.get("status") == s) for s in STATUS_COLORS}

    wb = Workbook()

    # Tab 1: Summary Dashboard
    ws_sum = wb.active
    ws_sum.title = "Summary"
    header_fill = PatternFill("solid", fgColor="1F2937")
    header_font = Font(color="FFFFFF", bold=True)

    summary_rows = [
        ("Project", project),
        ("Last Synced", str(date.today())),
        ("Total Work Packages", total),
        ("Overall Completion (%)", f"{avg_pct}%"),
        ("Done", counts["Done"]),
        ("In Progress", counts["In Progress"]),
        ("In QA", counts["In QA"]),
        ("Blocked", counts["Blocked"]),
        ("Not Started", counts["Not Started"]),
    ]
    ws_sum.append(["Metric", "Value"])
    for cell in ws_sum[1]:
        cell.fill = header_fill
        cell.font = header_font
    for row in summary_rows:
        ws_sum.append(list(row))
    ws_sum.column_dimensions["A"].width = 26
    ws_sum.column_dimensions["B"].width = 36

    # Tab 2: Work Packages
    ws = wb.create_sheet("Work Packages")
    headers = [
        "WP-ID", "Module", "Title", "Status", "% Done",
        "Dependencies", "Blockers", "QA Status", "Mantis IDs", "Remarks", "Updated"
    ]
    ws.append(headers)
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for w in wps:
        status = w.get("status", "Not Started")
        row = [
            w.get("id", ""),
            w.get("module", ""),
            w.get("title", ""),
            status,
            int(w.get("percent_complete", 0)),
            ", ".join(w.get("dependencies", [])),
            w.get("blockers", "None"),
            w.get("qa_status", "Pending"),
            ", ".join(str(m) for m in w.get("mantis_ids", [])),
            w.get("remarks", ""),
            w.get("updated", str(date.today())),
        ]
        ws.append(row)
        fill_hex = STATUS_COLORS.get(status, "FFFFFF")
        ws.cell(row=ws.max_row, column=4).fill = PatternFill("solid", fgColor=fill_hex)

    widths = [10, 18, 30, 14, 9, 20, 26, 14, 16, 40, 13]
    for idx, width in enumerate(widths, start=1):
        col_letter = ws.cell(row=1, column=idx).column_letter
        ws.column_dimensions[col_letter].width = width

    wb.save(EXCEL_FILE)
    print(f"Synced {EXCEL_FILE} | {total} WPs | Overall: {avg_pct}% | Done: {counts['Done']} | Blocked: {counts['Blocked']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
