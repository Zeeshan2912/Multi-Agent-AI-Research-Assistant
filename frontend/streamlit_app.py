import streamlit as st
import requests
import os

st.set_page_config(page_title="AI Research Assistant", layout='wide')
st.title("🔎 Multi-Agent AI Research Assistant")

query = st.text_area("Enter your research query", height=140)
mode = st.selectbox("Report mode", ["quick","full"], index=1)

if st.button("Run Research"):
    if not query.strip():
        st.error("Please enter a query")
    else:
        with st.spinner('Running pipeline...'):
            r = requests.post("http://localhost:8000/run_pipeline", json={"query": query, "mode": mode})
            if r.status_code != 200:
                st.error(r.text)
            else:
                data = r.json()
                st.success('Job completed')
                st.subheader('Executive Summary')
                st.markdown(data['report_markdown'].split('\n')[1])

                st.subheader('Full Report (Markdown)')
                st.code(data['report_markdown'], language='markdown')

                st.subheader('Visuals')
                for c in data.get('charts', []):
                    if os.path.exists(c):
                        st.image(c, use_column_width=True)

                st.subheader('Tables')
                for t in data.get('tables', []):
                    st.table(t)

                # Download buttons
                with open(data['pdf_report'], 'rb') as f:
                    st.download_button('⬇️ Download PDF', f, file_name='research_report.pdf')
                with open(data['md_report'], 'rb') as f:
                    st.download_button('⬇️ Download Markdown', f, file_name='research_report.md')
