import streamlit as st

# create sidebar add product form 
st.sidebar.title("Product Form")

# get product name using text_input() on the sidebar
product_name = st.sidebar.text_input("Enter Product Name:")

# get product category using selectbox() on the sidebar
product_category = st.sidebar.selectbox("Select Category",["Electronics", "Clothing", "Food", "Books", "Furniture"])

# get category using number_input() on the sidebar
product_price = st.sidebar.number_input("Enter Product Price:")

# check add product button with if condition is true 
# then display product detail
if st.sidebar.button("Add Product"):

    # display success message
    st.success("product added successfully")

    # display the product details like product name ,category and price 
    st.title("Added Product Details:")
    st.write(f"Product name:{product_name}")
    st.write(f"Product Category:{product_category}")
    st.write(f"Product Price:{product_price}")