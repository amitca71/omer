import streamlit as st
import random
import time

# כותרת האפליקציה
st.title("בודק האומניק הגדול 🤖")

st.write("הכנס את הפרטים כדי לבדוק האם הדמות היא אומניקית (Omnic) או לא:")

# תיבות קלט מהמשתמש
name = st.text_input("שם הדמות:")
description = st.text_input("תיאור הדמות:")

# כפתור הבדיקה
if st.button('בדוק סטטוס אומניק...'):
    if name and description:
        # יצירת אפקט של "טעינה" כדי להוסיף מתח
        with st.spinner('סורק נתונים ביולוגיים ודיגיטליים...'):
            time.sleep(1.5)
            
            # בחירה אקראית
            is_omnic = random.choice([True, False])
            
            if is_omnic:
                st.subheader(f"התוצאה עבור {name}:")
                st.success("זהו אומניק! 🤖")
                st.info(f"התיאור '{description}' תואם למערכות רובוטיות מתקדמות.")
                st.balloons() # חגיגה אם זה אומניק
            else:
                st.subheader(f"התוצאה עבור {name}:")
                st.error("לא אומניק. 👤")
                st.warning(f"למרות התיאור '{description}', מדובר ביצור אורגני לחלוטין.")
    else:
        st.warning("בבקשה מלא גם שם וגם תיאור לפני הבדיקה!")
