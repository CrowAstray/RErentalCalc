import streamlit as st
import pandas as pd
st.header('Real Estate Rental Calculator')
HP = st.sidebar.slider('House_price',min_value=1, max_value=1000000)  
MR = st.sidebar.slider('Monthly_rent',min_value=1, max_value=1000000)  
DP = st.sidebar.slider('Down_payment',min_value=0, max_value=1000000)  
LY = st.sidebar.slider('Loan_term_in_years',min_value=1, max_value=30)  
AI = st.sidebar.slider('Annual_Interest',min_value=0.01, max_value=100.00)  
MT = st.sidebar.slider('Monthly_taxes',min_value=1, max_value=1000)  
P = HP-DP  #Principal
AIP = AI/100 #Ann interest in percentage
MRV = (MR/HP) *100 if HP > 0 else 0  #Monthly Rent-to-Value
AGR = (MR*12) #Annual Gross Rental
MIR = (AIP/12) #Monthly Rate
NP= LY*12 #Number of Payments
MRR = MIR / (1-(MIR+1)**(-NP)) #Monthly rate
MGR = MRR* P #Monthly Mortgage
AP= AGR - ((MGR + MT)*12) #Annual Profit


st.write(f'House_payment: ${HP}')
st.write(f'Down_payment{round((DP/HP)*100)}%:  ${DP}')
st.write(f'Principal: ${P} {round((DP/HP)*100)} %')
st.write(f'Monthly Mortgage: ${MGR}')
st.write(f'Monthly_Rent_to_Value_Ratio:{round(MRV)} %')
st.write(f'Annual Gross Rental: ${AGR}')
st.write(f'Annual Profit: ${AP}')
