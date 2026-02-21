import streamlit as st
import numpy as np

st.title("Pooling Operations Visualizer")

# ---------- MATRIX ----------
A = np.array([
[3,4,8,9,12,13,14,14],
[30,1,7,11,33,4,7,19],
[6,2,6,12,33,5,8,18],
[7,3,5,14,34,6,3,6],
[17,4,4,16,38,7,2,3],
[13,5,3,17,34,8,6,2],
[18,6,2,18,30,9,7,1],
[32,7,1,45,3,4,3,0]
])

st.subheader("Input Matrix (8×8)")
st.write(A)


# ---------- POOLING FUNCTION ----------
def pooling(A, h, w, mode):

    rows, cols = A.shape

    row_starts = list(range(0, rows, h))
    if row_starts[-1] != rows-h:
        row_starts[-1] = rows-h

    col_starts = list(range(0, cols, w))
    if col_starts[-1] != cols-w:
        col_starts[-1] = cols-w

    output = []

    for r in row_starts:
        row=[]
        for c in col_starts:
            block = A[r:r+h , c:c+w]

            if mode == "min":
                row.append(block.min())

            elif mode == "max":
                row.append(block.max())

            elif mode == "avg":
                row.append(round(block.mean(),2))

        output.append(row)

    return np.array(output)


# ---------- USER INPUT ----------
st.sidebar.header("Window Settings")

h = st.sidebar.number_input("Window Height", min_value=1, max_value=8, value=2)
w = st.sidebar.number_input("Window Width", min_value=1, max_value=8, value=2)

mode = st.sidebar.selectbox(
    "Select Pooling Type",
    ["min","max","avg"]
)

# ---------- RESULT ----------
st.subheader("Output Matrix")

result = pooling(A,h,w,mode)
st.write(result)
