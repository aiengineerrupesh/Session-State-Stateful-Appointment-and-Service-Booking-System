import streamlit as st
import datetime
st.title("📅  Session - Based Booking System")
if "booking" not in st.session_state:
    st.session_state.booking=[]
selected_date=st.date_input("select date")
selected_time=st.time_input("select time",value=datetime.time(10,0))
selected_service=st.selectbox("select service",["consultation","premium","Emergency"])
selected_duration=st.number_input("select duration",min_value=1,max_value=8,step=1)
price={"consultation":500,"premium":1000,"Emergency":1500}
cost=price[selected_service]*selected_duration
st.info(f"💰cost: ₹ {cost}")
clicked=st.button("confirm Booking")
if clicked:
    booking={
            "date":selected_date,
            "time":selected_time,
            "service":selected_service,
            "duration":selected_duration,
            "cost":cost
           }
   
    st.session_state.booking.append(booking)
    st.success("✅ confirm saved in session")
st.header("📅your Bookings")
if st.session_state.booking:
    for i,b in enumerate(st.session_state.booking,start=1):
        st.write(f"{i} .{b['date']} at {b['time']} | {b['service']}| {b['duration']}h | ₹{b['cost']}")
else:
     st.write("no Booking")


        

