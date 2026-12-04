import streamlit as st

# display task title message
st.title("Price Calculator")

# create price variable which store price from user number_input()
price = st.number_input("Enter Price:")

#create discount variable which store percentage value from user input using .slider() 
discount = st.slider("Percetange",0,50,0)

# validated button click calculation button or not
if st.button("Calculate"):
    # if button is clicked  perform below code

    # print price original price,discounted percentage
    st.write(f"Original Price:{price}")
    st.write(f"Discount:{discount}%")

    # calculate final price after discounted price
    final_price = price-price*(discount/100)

    # display success message using streamlit success()
    st.success(f"Final Price:{final_price}")
    
    # create list variable  with price,discount and final price 
    data = [
        ["Original Price", price],
        ["Discount Percentage", f"{discount}%"],
        ["Final Price", final_price]
    ]

    # show data list variable using streamlit .table()
    st.table(data)