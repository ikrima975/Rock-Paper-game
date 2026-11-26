import streamlit as st
st.title("Rock Paper Scissors")
st.write("Choose your move:")
computer = "Rock"

if st.button("Rock"):
    if computer == "Rock":
        st.info("It's a Draw")

if st.button("paper"):
    if computer == "rock":
        st.success("you win ez")
if st.button("scissors"):
    if computer == "rock":
        st.error("computer is the winner lock in")
st.write("computers choice is THE ROCK")