import streamlit as st
import requests

import streamlit as st

st.set_page_config(
    page_title="Hadith Nabawi ﷺ",
    page_icon="🕌",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
    background: linear-gradient(180deg,#f4f8f2,#e8f5e9);
}

/* Main Heading */
h1{
    color:#0B6E4F;
    text-align:center;
    font-family:Georgia;
    font-weight:bold;
}

/* Select Boxes */
div[data-baseweb="select"]{
    border-radius:12px;
    border:2px solid #0B6E4F;
}

/* Labels */
label{
    color:#0B6E4F !important;
    font-weight:bold;
}

/* Hadith Number */
h2{
    color:#B8860B;
    text-align:center;
}

/* Arabic Hadith */
.stAlert:nth-of-type(1){
    background:#fff8e1;
    border-left:6px solid #B8860B;
    color:black;
    font-size:26px;
    direction:rtl;
    text-align:right;
}

/* Urdu */
.stAlert:nth-of-type(2){
    background:#e8f5e9;
    border-left:6px solid #2E8B57;
    color:black;
    font-size:18px;
}

/* English */
.stAlert:nth-of-type(3){
    background:#e3f2fd;
    border-left:6px solid #1565C0;
    color:black;
    font-size:18px;
}

/* Buttons */
.stButton>button{
    background:#0B6E4F;
    color:white;
    border-radius:10px;
    border:none;
    font-weight:bold;
}

.stButton>button:hover{
    background:#145A32;
    color:white;
}

hr{
    border:1px solid #B8860B;
}

</style>
""", unsafe_allow_html=True)



st.markdown("""
<h1>🕌 Hadith Nabawi ﷺ</h1>
<p style='text-align:center;color:#555;font-size:18px;'>
بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ
</p>
""", unsafe_allow_html=True)

st.title("Hadith Nabawi SAW")


meriHbooks=requests.get("https://hadithapi.com/api/books?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e")


allBooksDATA= meriHbooks.json()["books"]


options=[]


for b in allBooksDATA:
    options.append(f"{b["bookName"]} | {b["bookSlug"]}")




itemBook=st.selectbox("choose the H book",options)

bookSlug=itemBook.split(" | ")[1]



st.write(bookSlug)


meriHChapters =requests.get(f"https://hadithapi.com/api/{bookSlug}/chapters?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e")


allChapDATA= meriHChapters.json()["chapters"]


optionsChap=[]

for c in allChapDATA:
    optionsChap.append(f"{c["chapterNumber"]} | {c["chapterArabic"]} | {c["chapterUrdu"]}")


itemchap=st.selectbox("choose the Chapters",optionsChap)


chapterNO=itemchap.split(" | ")[0]


hadith= requests.get(f"https://hadithapi.com/api/hadiths/?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e&book={bookSlug}&chapter={itemchap}&paginate={100000}")



allHadith =hadith.json()["hadiths"]["data"]


for a in allHadith:
    st.title(a["hadithNumber"])
    st.info(a["hadithArabic"])
    st.success(a["hadithUrdu"])
    st.warning(a["hadithEnglish"])



