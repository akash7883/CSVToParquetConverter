import streamlit as st
import pandas as pd
import io
import json
import zipfile
from core.converter import CSVToParquetConverter 


st.set_page_config(page_title="Data Engine", page_icon="🚀")
st.title(''' Hi ! :rainbow[Welcome to CSV to Parquet Converter Engine] ''')

st.markdown("Upload one/multiple CSV's , and I'll optimize it into a production-grade Parquet files.")


col1, col2 = st.columns(2)
with col1:
    data_files = st.file_uploader("Upload CSVs", type="csv", accept_multiple_files=True)
with col2:
    schema_files = st.file_uploader("Upload JSON Schemas", type="json", accept_multiple_files=True)

if data_files and schema_files:
    schema_map = {}
    for s_file in schema_files:
        base_name = s_file.name.replace("_schema.json", "").replace(".json", "")
        schema_map[base_name] = json.load(s_file)
    if st.button("🚀 Process with Schema Mapping"):
        zip_buffer = io.BytesIO()
        success_count = 0
        error_logs = []
        with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED, False) as zip_file:
            with st.spinner('🛠️ Processing your batch... Please wait while we optimize the data.'):
                for d_file in data_files:
                    name = d_file.name.replace(".csv", "")
                    if name in schema_map:
                        try:
                            st.spinner(f"Processing {success_count} files")
                            engine = CSVToParquetConverter(schema_map[name])
                            df = pd.read_csv(d_file)
                            processed_df = engine.apply_schema(df)
                            p_buffer = engine.to_parquet_buffer(processed_df)
                            zip_file.writestr(f"{name}.parquet", p_buffer.getvalue())
                            success_count += 1
                            
                        except Exception as e :
                            error_logs.append(f"❌ {d_file.name}: {str(e)}")
                    else:
                        error_logs.append(f"⚠️ {d_file.name}: No matching schema found.")

        st.success(f"Successfully processed {success_count} files.")
        if error_logs:
            with st.expander("View Warnings/Errors"):
                for log in error_logs:
                    st.write(log)

        if success_count > 0:
            st.divider()
            zip_buffer.seek(0)
            st.download_button("📥 Download Parquet ZIP", data=zip_buffer, file_name="processed_data.zip")



