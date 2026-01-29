import streamlit as st

# header
st.header("Anurag University Student Records Management")

# title of the app
st.title("Welcome to the Student Management System")

# subheader of the app
st.subheader("Manage students records efficiently and effectively")

# horizpontal line
st.markdown("---")

#text method to display information
st.text("This application allows you to perform CRUD operations on student records using a MYSQL database.")

#write method to provide additional details
st.write("Hello Streamlit")
st.write(123)
st.write([4,5,6])
st.write({"name": "dishmitha", "age": 20})

# markdown method to display formatted text
st.markdown("### Features:\n- Add new student records\n- View existing student records\n- Update student information\n- Delete student records")
st.markdown("ITALIC TEXT")
st.markdown("**BOLD TEXT**")
st.markdown("- Item 1\n- Item 2\n- Item 3")

st.markdown("<h3 style='color:red'>red text</h3>",unsafe_allow_html=True)
st.caption("this is caption for the student management system")
#code method
st.code("""
  def add(a, b):
    return a + b
    """, language='python')
#latex method
st.latex(r'''
         a^2 + b^2 = c^2
         ''')  
#divider   
st.divider()
#button
if st.button("click me"):
    st.write("button clicked")
    st.success("operation successful")
    st.balloons()
else:
    st.write("button not clicked")
    st.error("error occurred")    
#text input method
name=st.text_input("enter your name:")
st.write(f"hello,{name}!")   
if name.isalpha() or name=="":
    st.success("valid name")
else:
    st.error("invalid name")
    #age input
age=st.number_input("enter your age:",min_value=1,max_value=100,step=1)
st.write("your age is:",age)
     #feedback area
feedback=st.text_area("enter your feedback:")
st.write("thankyou for feedback",feedback)    
#checkbox
if st.checkbox("i agree to the terms and conditions"):
    st.write(" thankyou for agreeing")
#radio buttons
gender=st.radio("select your gender:",("male","female","other"))
st.write("you selected:",gender)
#selectbox
course=st.selectbox("select your course:",["python","java","c++","javascript"])
st.write("you selected:",course)
#multiselect
languages=st.multiselect("select the languages you know:",["python","java","c++","javascript","ruby","go","c#"])
st.write("you selected:",languages)
#slider
rating=st.slider("rate our application:",min_value=1,max_value=10,step=1)
st.write("you rated us:",rating)  
#file uploader
uploaded_file=st.file_uploader("upload your profile picture:",type=["jpg","png","jpeg"])
if uploaded_file is not None:
    st.image(uploaded_file)
    st.success("file uploaded successfully")
    st.divider()
#form method
with st.form("student_form"):
    name=st.text_input("enter name:")
    age=st.number_input("enter age:",min_value=1,max_value=100,step=1) 
    course=st.selectbox("select course:",["python","java","c++","javascript"])
    submit_button=st.form_submit_button("submit")   
    if submit_button:
        st.write(" name:",name)
        st.write(" age:",age)
        st.write("course:",course)
        st.success("form submitted successfully")    
st.divider()
    #login in the form
with st.form("login_form"):
    username=st.text_input("enter username:")
    password=st.text_input("enter password:",type="password")
    login_button=st.form_submit_button("login")
    if login_button:
            st.success("login successful")
st.divider()
    #columns
col1,col2,col3=st.columns(3)
with col1:
    st.header("column 1")
    st.write("this is column 1")
with col2:
    st.header("column 2")
    st.write("this is column 2")    
with col3:      
    st.header("column 3")
    st.write("this is column 3")
st.divider()
#container method to create a container
container=st.container()
container.write("this is inside the container")
container.button("click me too")
container.success("container operation successful")
st.divider()
#table method to display data in tabular format
data={
    "Name":["Anurag","Dishmitha","Ravi"],
    "Age":[21,20,22],
    "Course":["Python","Java","C++"]
}
st.table(data)
st.divider()
#sidebar method to create a sidebar
st.sidebar.title("menu ")
option=st.sidebar.selectbox("choose page:",["home","about","contact"])
st.sidebar.write("you selected:",option)
st.divider()
@st.cache_data
def load_data():
     return[1,2,3,4]
data=load_data()
st.write(data)
st.divider()       