# Python Streamlit Assignment

A collection of beginner-friendly Streamlit web applications located in `streamlit_assignment/`, demonstrating core Streamlit widgets, layouts, calculations, and data visualization.

## Project Structure

```text
Python_Streamlit/
├── ReadMe.md
└── streamlit_assignment/
    ├── app_basic.py
    ├── app_discount.py
    ├── app_product_form.py
    └── app_dashboard.py
```

## Applications

### 1. Basic Greeting App (`streamlit_assignment/app_basic.py`)
- Displays a page title (`"Welcome to Streamlit"`).
- Takes the user's name via `st.text_input`.
- Displays a personalized greeting (`Hello, <name>!`) when the **Greet Me** button (`st.button`) is clicked.

### 2. Price & Discount Calculator (`streamlit_assignment/app_discount.py`)
- Displays a page title (`"Price Calculator"`).
- Accepts a price via `st.number_input` and a discount percentage (`0`–`50%`) via `st.slider`.
- On clicking **Calculate**, computes the final price (`price - price * (discount / 100)`), shows a confirmation banner via `st.success`, and renders a breakdown table (`st.table`) with Original Price, Discount Percentage, and Final Price.

### 3. Sidebar Product Form (`streamlit_assignment/app_product_form.py`)
- Places a **Product Form** in the sidebar (`st.sidebar`) with:
  - Product name (`st.sidebar.text_input`)
  - Category selector (`st.sidebar.selectbox`: `Electronics`, `Clothing`, `Food`, `Books`, `Furniture`)
  - Product price (`st.sidebar.number_input`)
- On clicking **Add Product**, displays a success message (`st.success`) and renders the submitted product details in the main view.

### 4. Simple Sales Dashboard (`streamlit_assignment/app_dashboard.py`)
- Displays a `"Simple Sales Dashboard"` title and description.
- Uses `st.selectbox` to let the user pick a month (`January`, `February`, `March`, `April`) backed by a static sales dictionary (`1200`, `1500`, `900`, `2000`).
- Shows the selected month's sales figure with `st.metric`.
- Visualizes all monthly sales values in a bar chart under `"Monthly Sales Overview"` using `st.bar_chart`.

## Prerequisites & Setup

- Python 3.x (tested with `.venv` containing Streamlit `1.68.0`)
- `streamlit` package

Activate the virtual environment (or install `streamlit` if setting up fresh):

**Git Bash (Windows):**
```bash
source .venv/Scripts/activate
pip install streamlit
```

**PowerShell (Windows):**
```powershell
.\.venv\Scripts\Activate.ps1
pip install streamlit
```

## Running the Apps

Run any of the apps from the project root using `streamlit run`:

```bash
streamlit run streamlit_assignment/app_basic.py
streamlit run streamlit_assignment/app_discount.py
streamlit run streamlit_assignment/app_product_form.py
streamlit run streamlit_assignment/app_dashboard.py
```

*(Without activating `.venv`, you can run directly via `.venv/Scripts/streamlit run <file>` in Git Bash or `.\.venv\Scripts\streamlit.exe run <file>` in PowerShell.)*
