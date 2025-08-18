from io import BytesIO
import pandas as pd

def to_excel_bytes(sheets: dict[str, pd.DataFrame]) -> bytes:
    bio = BytesIO()
    with pd.ExcelWriter(bio, engine="xlsxwriter") as xl:
        for name, df in sheets.items():
            df.to_excel(xl, sheet_name=name, index=False if not isinstance(df, pd.Series) else True)
    return bio.getvalue()