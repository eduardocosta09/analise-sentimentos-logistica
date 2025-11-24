import re
import pandas as pd

def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ''
    text = text.lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def preprocess_dataframe(df: pd.DataFrame, text_col: str='texto') -> pd.DataFrame:
    df = df.copy()
    df['texto_limpo'] = df[text_col].apply(clean_text)
    return df
