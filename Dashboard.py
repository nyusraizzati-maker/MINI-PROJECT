import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px


st.image('HLI2.jpg')

st.date_input("Select a date")

st.title("""Welcome to my Dashboard
This is my first time using streamlit.""")

#upload data
#upload_file = st.file_uploader("Please upload here:", type = 'csv')


#df = pd.read_csv(r"C:\Users\welcome\Desktop\BSMS1306\streamlit\Tips.csv")
df = pd.read_csv("health.csv")
#df = pd.read_csv(upload_file)

#show data
st.subheader("Raw Data")
st.write(df)

#pie chart
st.subheader("Pie Chart ")
pie_column = st.selectbox("Choose a column for Pie Chart", df.columns)

# Count values for the selected column
counts = df[pie_column].value_counts()

fig, ax = plt.subplots()
ax.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",   # show percentages
    startangle=90
)
ax.set_title(f"Distribution of {pie_column}")

st.pyplot(fig)


# --- Interactive Plotly Histogram ---
st.subheader("Interactive Histogram (Plotly)")
column_plotly = st.selectbox("Choose a column (Plotly)", df.columns)
fig_plotly = px.histogram(df, x=column_plotly,
                          color_discrete_sequence=["purple"])
fig_plotly.update_traces(marker_line_color="black", marker_line_width=2)
st.plotly_chart(fig_plotly, use_container_width=True)


# --- Group Comparison with Bar Chart ---
st.subheader("Group Comparison (Bar Chart)")

group_column = st.selectbox("Choose a grouping column", df.columns)
value_column = st.selectbox("Choose a value column", df.columns)

if group_column and value_column:
    # Aggregate data by group
    grouped_df = df.groupby(group_column)[value_column].mean().reset_index()

    fig_bar = px.bar(
        grouped_df,
        x=group_column,
        y=value_column,
        color=group_column,
        title=f"Average {value_column} across {group_column}",
        text_auto=True  # shows values on bars
    )
    st.plotly_chart(fig_bar, use_container_width=True)

# --- Grouped Bar Chart for Multiple Properties ---
st.subheader("Grouped Bar Chart Comparison")

# Use unique keys for widgets
group_column = st.selectbox(
    "Grouping column (bar chart)",   # label changed
    df.columns,
    key="bar_group_column"
)

value_columns = st.multiselect(
    "Numeric properties to compare", # label changed
    df.select_dtypes(include='number').columns,
    key="bar_value_columns"
)

if group_column and value_columns:
    # Reshape data: melt numeric columns into long format
    melted_df = df.melt(
        id_vars=[group_column],
        value_vars=value_columns,
        var_name="Property",
        value_name="Value"
    )

    # Aggregate by group and property
    grouped_df = (
        melted_df.groupby([group_column, "Property"])["Value"]
        .mean()
        .reset_index()
    )

    fig_grouped_bar = px.bar(
        grouped_df,
        x=group_column,
        y="Value",
        color="Property",
        barmode="group",  # side-by-side bars
        title=f"Comparison of {', '.join(value_columns)} across {group_column}"
    )
    st.plotly_chart(fig_grouped_bar, use_container_width=True)


# --- Interactive Plotly Scatter ---
st.subheader("Interactive Scatter Plot (Plotly)")
x_column_plotly = st.selectbox("Choose x-axis (Plotly)", df.columns)
y_column_plotly = st.selectbox("Choose y-axis (Plotly)", df.columns)
fig_scatter = px.scatter(df, x=x_column_plotly, y=y_column_plotly,
                          # if 'sex' column exists
                         color_discrete_sequence=["yellow", "red"])
st.plotly_chart(fig_scatter, use_container_width=True)



#fig = px.scatter(df, x=x_column, y = y_column,color ='sex' , color_discrete_sequence= ['yellow', 'red'])
#st.plotly_chart(fig)

