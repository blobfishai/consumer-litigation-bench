"""Read formulae side by side with cached source values. Never execute workbook code."""
from io import BytesIO
from openpyxl import load_workbook
from openpyxl.utils.cell import range_boundaries, get_column_letter


def inspect(data):
    formulas, values = [load_workbook(BytesIO(data), read_only=True, data_only=flag, keep_links=False)
                        for flag in (False, True)]
    out = {}
    for sheet, cached in zip(formulas, values, strict=True):
        key = "sheet:" + sheet.title
        out[key] = sheet.title
        for left, right in zip(sheet, cached, strict=True):
            for cell, value in zip(left, right, strict=True):
                if cell.value is None:
                    continue
                content = str(cell.value)
                if cell.data_type == "f" and value.value is not None:
                    raw = value.value
                    content += " " + str(raw)
                out[key + "!" + cell.coordinate] = content
    formulas.close()
    values.close()
    return out


def cell_range(spans, locator):
    sheet, _, area = locator.partition("!")
    try:
        x, y, end_x, end_y = range_boundaries(area)
    except ValueError:
        return ""
    if None in (x, y, end_x, end_y) or not (1 <= x <= end_x <= 16384 and 1 <= y <= end_y <= 1048576):
        return ""
    if (end_x-x+1)*(end_y-y+1) > 25:
        return ""
    return "\n".join(spans.get(f"{sheet}!{get_column_letter(c)}{r}", "")
                     for r in range(y, end_y+1) for c in range(x, end_x+1))
