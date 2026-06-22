import pandas as pd

def export_to_excel(rows):

    df = pd.DataFrame(rows)

    df.to_excel(
        "jd_data.xlsx",
        index=False
    )

    print("Excel Created Successfully!")