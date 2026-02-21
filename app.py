import streamlit as st
import random
import time

# --- הגדרות הדף ---
st.set_page_config(page_title="גלאי האומניקים", page_icon="🤖")

st.title("🤖 האם עומר הוא אומניק?")
st.write("המערכת מבצעת סריקה קוונטית-ביומטרית כדי לגלות את האמת המטרידה...")

st.divider()

# --- כפתור הבדיקה ---
if st.button("סרוק את עומר עכשיו 🔍", use_container_width=True, type="primary"):
    
    # אנימציית טעינה בשביל המתח
    with st.spinner("מעבד נתונים ביולוגיים ומכניים..."):
        time.sleep(1.5) # עוצר את הקוד לשנייה וחצי
        
        # ההגרלה הגדולה (50% לכל צד)
        is_omnic = random.choice([True, False])
        
        # --- הצגת התוצאה ---
        if is_omnic:
            st.error("🚨 אזעקת אמת: עומר הוא אומניק! 🤖 היזהרו!")
            st.snow() # אפקט של שלג/דרמה
        else:
            st.success("✅ צפירת הרגעה: עומר הוא בן אדם רגיל (או לפחות סייבורג שמסתיר את זה ממש טוב) 🧑")
            st.balloons() # אפקט של בלונים לציון הניצחון האנושי
            
st.divider()
st.caption("פותח על ידי המעבדה לחקר האנושות.")
