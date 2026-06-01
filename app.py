from search import search
import sys
import streamlit as st
import pandas as pd
import time

# st.write(sys.executable)

st.title("medSearch")
st.markdown("By: Yasmeen Wood, Aksheytha Chelikavada, and Naga Harivadana Kalapatapu")
st.write("Biomedical Information Retrieval System for Respiratory Disease Literature. Built using TF-IDF, Inverted Indexing, Cosine Similarity, and Biomedical NLP")




user = st.text_input("Enter symptom query:")

df = pd.DataFrame({
    'Number of Results': [3, 6, 9, 12]
})

viewResults = st.selectbox("Select your number of results:", df["Number of Results"])

"You Selected", viewResults

if st.button("Search"):

    latest_iter = st.empty()
    bar = st.progress(0)
    for i in range(1, 100, 10):
        latest_iter.text(F"Searching..")
        bar.progress(i + 1)
        time.sleep(0.1)

    results = search(user, viewResults)

    bar.progress(100)
    bar.empty()
    


    if not results:
        st.text("There are no results for your search. Please try again.")
    
    for i, r in enumerate(results, start = 0):
        st.write(F"{i + 1}. {r["title"]}")
        st.write(F"Score - {r["score"]}")
        st.write(F"Journal - {r["journal"]}")
        st.write(F"Year - {r['year']}")
        st.write(F"PMID - {r['pmid']}")
        st.write(F"URL - {r['url']}")
        st.write(F"Abstract Preview - {r["abstract"][:500]}...")
        st.write("\n" + "=" * 80)

