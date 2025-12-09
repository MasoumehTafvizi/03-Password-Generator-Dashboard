import streamlit as st
from src.password_generators import PinGenerator, RandomPasswordGenerator, MemorablePasswordGenerator

st.image("./images/streamlit-dashboard-banner.png")  
st.title(":zap: Password Generator Dashboard")

option = st.selectbox(
    "Select a password generator:",
    ("PIN code Generator", "Random Password Generator", "Memorable Password Generator")
)

if option == "PIN code Generator":
    length = st.slider("Select the length of the pin code",4,32)
    generator = PinGenerator(length=length)
    PinCode = generator.generate()
    st.write(f'Your password is: `{PinCode}`')
elif option == "Random Password Generator":
    length = st.slider("Select the length of the password",8,100)
    include_symbols = st.toggle("Include Symbols")
    include_numbers = st.toggle("Inclde Numbers")
    generator = RandomPasswordGenerator(length=length,include_numbers=include_numbers, include_symbols=include_symbols )
    password = generator.generate()
    st.write(fr'Your password is: ``` {password} ```')
elif option == "Memorable Password Generator":
    number_of_words = st.slider("Select number of words",2,10)
    capitalization = st.toggle("Capitalization")
    seperator =  st.text_input("Seperator", value="-")
    generator = MemorablePasswordGenerator(number_of_words=number_of_words,capitalize=capitalization, seperator=seperator )
    memorablePassword = generator.generate()
    st.write(fr'Your password is: ``` {memorablePassword} ```')