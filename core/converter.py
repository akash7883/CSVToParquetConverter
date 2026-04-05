import pandas as pd
import io

class CSVToParquetConverter:
    def __init__(self, target_schema: dict):
        self.target_schema = target_schema

    def apply_schema(self, df: pd.DataFrame):
        """Applies the JSON schema to a DataFrame."""
        for col, dtype in self.target_schema.items():
            if col in df.columns:
                try:
                    df[col] = df[col].astype(dtype)
                except Exception as e:
                    print(f"Error converting {col} to {dtype}: {e}")
        return df

    def to_parquet_buffer(self, df: pd.DataFrame):
        buffer = io.BytesIO()
        df.to_parquet(buffer, engine='pyarrow', compression='snappy', index=False)
        buffer.seek(0)
        return buffer