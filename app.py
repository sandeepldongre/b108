import streamlit as st
import pandas as pd
import numpy as np

st.title('Hello Everyone')
st.write("We are in India")
df=pd.DataFrame(
    {
        "Names": ['a','b','c','d'],
        "Salary": [1000,5000,3000,10000]
    }
)

st.write('DataFrame is below')
st.write(df)

data=pd.DataFrame(np.random.randn(20,3),columns=['A','B','C'])
st.line_chart(data)
