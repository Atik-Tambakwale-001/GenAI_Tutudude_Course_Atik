import streamlit as st

# 1. Title and Description
st.title("Simple Sales Dashboard")
st.write("Select a month to view its sales and compare monthly sales in the chart below.")

# 2. Selectbox with months
months = ["January", "February", "March", "April"]
selected_month = st.selectbox("Select Month", months)

# 3. Static dictionary of monthly sales
sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000,
}

# 4. Display selected month's sales
st.metric(label=f"{selected_month} Sales", value=sales[selected_month])

# 5. Display bar chart of monthly sales
st.subheader("Monthly Sales Overview")
st.bar_chart(list(sales.values()))
