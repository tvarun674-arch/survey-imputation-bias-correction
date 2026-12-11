import streamlit as st
from model import run
st.set_page_config(page_title="Survey Bias Correction",layout="wide")
st.title("Survey Imputation and Bias Correction")
st.caption("Synthetic survey experiment — not real audience data")
n=st.slider("Population size",500,5000,2000,500)
seed=st.number_input("Random seed",0,100000,42)
if st.button("Run analysis"):
    st.session_state.results=run(n=n,seed=int(seed))
if "results" in st.session_state:
    metrics,table=st.session_state.results
    a,b,c=st.columns(3)
    a.metric("Population",metrics["population_size"])
    b.metric("Survey sample",metrics["sample_size"])
    c.metric("Lowest RMSE",f'{table.rmse.min():.3f}')
    table=table.assign(unweighted_error=(table.unweighted_mean-table.population_mean).abs(),weighted_error=(table.weighted_mean-table.population_mean).abs())
    st.subheader("Imputation error (lower is better)")
    st.bar_chart(table.set_index("method")[["rmse"]])
    st.subheader("Absolute population mean estimation error")
    st.bar_chart(table.set_index("method")[["unweighted_error","weighted_error"]])
    st.dataframe(table)
    st.download_button("Download CSV",table.to_csv(index=False),"survey_results.csv","text/csv")
