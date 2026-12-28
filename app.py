import streamlit as st
from pathlib import Path
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(page_title="IQR Outlier Review",layout="wide")
st.title("📊 IQR Outlier Review")
st.caption("IQR Outlier Review | Retail analytics")
st.info("Why use it? IQR = Q3 − Q1. Values outside Q1−1.5×IQR and Q3+1.5×IQR are potential outliers.")
up=st.file_uploader("Upload your CSV (optional)",type=["csv"])
@st.cache_data
def sample(): return pd.read_csv(Path(__file__).with_name("retail_customer_orders.csv"))
data=pd.read_csv(up) if up else sample()
if data.empty:
    st.error("The CSV contains no rows. Upload a non-empty dataset.")
    st.stop()
st.write("Business problem: Detect extreme delivery times or order values with IQR fences.")
st.write("How it works: inspect data → apply the technique → review/export the result.")
st.dataframe(data.head(10),width="stretch")
numeric_cols=data.select_dtypes(include="number").columns.tolist()
if not numeric_cols:
    st.error("The CSV must contain at least one numeric column.")
    st.stop()
col=st.selectbox("Numeric column",numeric_cols)
mult=st.slider("IQR multiplier",1.0,3.0,1.5,.1)
q1,q3=data[col].quantile([.25,.75]); iqr=q3-q1
lo,hi=q1-mult*iqr,q3+mult*iqr
flag=data[col].notna() & ((data[col]<lo)|(data[col]>hi))
st.write(f"Q1={q1:.2f} | Q3={q3:.2f} | IQR={iqr:.2f} | fences=({lo:.2f}, {hi:.2f})")
fig,ax=plt.subplots(); sns.boxplot(x=data[col],ax=ax); st.pyplot(fig); plt.close(fig)
st.metric("Potential outliers",int(flag.sum())); st.dataframe(data.loc[flag])
st.download_button("Download IQR rows",data.loc[flag].to_csv(index=False).encode(),"iqr_outliers.csv")
