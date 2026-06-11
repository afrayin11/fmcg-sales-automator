import pandas as pd

def clean_and_filter_data(file_path, area_code="SAMP-"):
    """
    Membaca data raw sales, memfilter berdasarkan kode area outlet,
    dan membersihkan data kosong.
    """
    try:
        df = pd.read_excel(file_path)
        # Filter khusus untuk kode toko di area tertentu (default: SAMP-)
        filtered_df = df[df['Store_Code'].str.startswith(area_code, na=False)]
        
        # Hapus baris yang tidak memiliki data kompetitor
        cleaned_df = filtered_df.dropna(subset=['Competitor_Mapping'])
        return cleaned_df
    except Exception as e:
        print(f"Error processing file: {e}")
        return None

def generate_pivot_summary(df):
    """
    Membuat pivot table untuk status PO berdasarkan pemetaan kompetitor.
    """
    if df is not None:
        pivot = pd.pivot_table(
            df, 
            values='Volume_Sales', 
            index=['Competitor_Mapping'], 
            columns=['PO_Status'], 
            aggfunc='sum',
            fill_value=0
        )
        return pivot
    return None
