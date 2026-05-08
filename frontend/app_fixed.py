import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="Nyay Sahayak - Legal AI", page_icon="⚖️", layout="wide")

import os.path
if os.path.exists("frontend/styles.css"):
    with open("frontend/styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Bengali": "bn",
    "Telugu": "te",
    "Marathi": "mr",
    "Tamil": "ta",
    "Urdu": "ur",
    "Gujarati": "gu",
    "Kannada": "kn",
    "Odia": "or",
    "Malayalam": "ml",
    "Punjabi": "pa"UI_TRANSLATIONS = {
    "en": {
        "title": "Nyay Sahayak",
        "subtitle": "AI Legal Aid for India",
        "select_lang": "🌐 Select Language",
        "emergency": "🚨 Emergency Helplines",
        "online": "System Status: Online 🟢",
        "offline": "System Status: Offline 🔴",
        "welcome": "Welcome to Nyay Sahayak",
        "tagline": "Ask any legal query related to Indian Law, and I will strictly base my advice on official Acts and Sections.",
        "input_placeholder": "E.g., What are my rights if I am arrested without a warrant?",
        "spinner": "Analyzing legal framework...",
        "sources": "View Legal Sources",
        "helplines": {
            "112": "National Emergency",
            "181": "Women Helpline",
            "1091": "Women in Distress",
            "1098": "Child Helpline",
            "155260": "Cyber Crime",
            "14567": "Senior Citizen"
        }
    },
    "hi": {
        "title": "न्�ा� सहा�क",
        "subtitle": "भारत के लिए एआई कानूनी सहा�ता",
        "select_lang": "🌐 भाषा चुनें",
        "emergency": "🚨 आपातकालीन हेल्पलाइन",
        "online": "सिस्टम की स्थिति: ऑनलाइन 🟢",
        "offline": "सिस्टम की स्थिति: ऑफ़लाइन 🔴",
        "welcome": "न्�ा� सहा�क में आपका स्वागत है",
        "tagline": "भारती� कानून से संबंधित कोई भी कानूनी प्रश्न पूछें, और मैं अपनी सलाह कड़ाई से आधिकारिक अधिनि�मों और धाराओं पर आधारित करूँगा।",
        "input_placeholder": "जैसे, अगर मुझे बिना वारंट के गिरफ्तार कि�ा जाता है तो मेरे अधिकार क्�ा हैं?",
        "spinner": "कानूनी ढांचे का विश्लेषण कर रहा है...",
        "sources": "कानूनी स्रोत देखें",
        "helplines": {
            "112": "राष्ट्री� आपातकाल",
            "181": "महिला हेल्पलाइन",
            "1091": "संकट में महिलाएं",
            "1098": "चाइल्ड हेल्पलाइन",
            "155260": "साइबर अपराध",
            "14567": "वरिष्ठ नागरिक"
        }
    },
    "bn": {
        "title": "ন্�া�় সহা�়ক",
        "subtitle": "ভারতের জন্� এআই আইনি সহা�়তা",
        "select_lang": "🌐 ভাষা নির্বাচন করুন",
        "emergency": "🚨 জরুরি হেল্পলাইন",
        "online": "সিস্টেম স্ট্�াটাস: অনলাইন 🟢",
        "offline": "সিস্টেম স্ট্�াটাস: অফলাইন 🔴",
        "welcome": "ন্�া�় সহা�়ক-এ আপনাকে স্বাগতম",
        "tagline": "ভারতী�় আইন সম্পর্কিত �েকোনো আইনি জিজ্ঞাসা জিজ্ঞাসা করুন, এবং আমি কঠোরভাবে আমার পরামর্শ অফিসি�়াল আইন এবং ধারার উপর ভিত্তি করে দেব।",
        "input_placeholder": "�েমন, ও�়ারেন্ট ছাড়া আমাকে গ্রেপ্তার করা হলে আমার অধিকার কি?",
        "spinner": "আইনি কাঠামো বিশ্লেষণ করা হচ্ছে...",
        "sources": "আইনি উৎস দেখুন",
        "helplines": {
            "112": "জাতী�় জরুরি অবস্থা",
            "181": "মহিলা হেল্পলাইন",
            "1091": "বিপদে নারী",
            "1098": "চাইল্ড হেল্পলাইন",
            "155260": "সাইবার ক্রাইম",
            "14567": "প্রবীণ নাগরিক"
        }
    },
    "ta": {
        "title": "நி�ா� சகா�க��",
        "subtitle": "இந��தி�ாவிற��கான AI சட��ட உதவி",
        "select_lang": "🌐 ம��ழி���த�� த��ர��ந��த��ட��க��கவ��ம��",
        "emergency": "🚨 அவசர உதவி எண��கள��",
        "online": "கணினி நில��: ஆன��ல��ன�� 🟢",
        "offline": "கணினி நில��: ஆஃப��ல��ன�� 🔴",
        "welcome": "நி�ா� சகா�க��கிற��க�� வரவ��ற��கிற��ம��",
        "tagline": "இந��தி�ச�� சட��டம�� த��டர��பான எந��தவ��ர�� சட��ட விசாரண��������ம�� க��ள��ங��கள��, எனத�� ஆல��சன����� நான�� அதிகாரப��ப��ர��வ சட��டங��கள�� மற��ற��ம�� பிரிவ��களின�� அடிப��பட���ில�� கண��டிப��பாக வழங��க��வ��ன��.",
        "input_placeholder": "உதாரணமாக, வாரண��ட�� இல��லாமல�� நான�� க��த�� ச������ப��பட��டால�� எனத�� உரிம��கள�� என��ன?",
        "spinner": "சட��டக�� கட��டம��ப��ப�� ஆ���வ�� ச�����கிறத��...",
        "sources": "சட��ட ஆதாரங��கள��க�� காண��க",
        "helplines": {
            "112": "த��சி� அவசரநில��",
            "181": "ப��ண��கள�� உதவி எண��",
            "1091": "த��ன��பத��தில�� உள��ள ப��ண��கள��",
            "1098": "க��ழந��த��கள�� உதவி எண��",
            "155260": "ச��பர�� க��ற��றம��",
            "14567": "ம��த��த க��டிமக��கள��"
        }
    },
    "te": {
        "title": "న్�ా� సహా�క్",
        "subtitle": "భారతదేశం కోసం AI చట్టపరమైన సహా�ం",
        "select_lang": "🌐 భాషను ఎంచుకోండి",
        "emergency": "🚨 అత్�వసర హెల్ప్‌లైన్‌లు",
        "online": "సిస్టమ్ స్థితి: ఆన్‌లైన్ 🟢",
        "offline": "సిస్టమ్ స్థితి: ఆఫ్లైన్ 🔴",
        "welcome": "న్�ా� సహా�క్‌కు స్వాగతం",
        "tagline": "భారతీ� చట్టానికి సంబంధించిన ఏదైనా చట్టపరమైన ప్రశ్నను అడగండి మరి�ు నేను ఖచ్చితంగా అధికారిక చట్టాలు మరి�ు సెక్షన్ల ఆధారంగా నా సలహాను అందిస్తాను.",
        "input_placeholder": "ఉదాహరణకు, వారెంట్ లేకుండా నన్ను అరెస్టు చేస్తే నా హక్కులు ఏమిటి?",
        "spinner": "చట్టపరమైన ఫ్రేమ్‌వర్క్‌ను విశ్લેషిస్తోంది...",
        "sources": "చట్టపరమైన మూలాలను వీక్షించండి",
        "helplines": {
            "112": "జాతీ� అత్�వసర పరిస్థితి",
            "181": "మహిళల హెల్ప్‌లైన్",
            "1091": "కష్టాల్లో ఉన్న మహిళలు",
            "1098": "చైల్డ్ హెల్ప్‌లైన్",
            "155260": "సైబర్ క్రైమ్",
            "14567": "సీని�ర్ సిటిజన్"
        }
    },
    "mr": {
        "title": "न्�ा� सहा�क",
        "subtitle": "भारतासाठी एआ� का�देशीर मदत",
        "select_lang": "🌐 भाषा निवडा",
        "emergency": "🚨 आपत्कालीन हेल्पलाइन",
        "online": "सिस्टम स्थिती: ऑनलाइन 🟢",
        "offline": "सिस्टम स्थिती: ऑफलाइन 🔴",
        "welcome": "न्�ा� सहा�क मध्�े आपले स्वागत आहे",
        "tagline": "भारती� का�द्�ाशी संबंधित कोणतीही का�देशीर विचारणा करा आणि मी माझा सल्ला अधिकृत का�दे आणि कलमांवर आधारित देईन.",
        "input_placeholder": "उदा. वॉरंटशिवा� अटक झाल्�ास माझे अधिकार का� आहेत?",
        "spinner": "का�देशीर चौकटीचे विश्लेषण करत आहे...",
        "sources": "का�देशीर स्रोत पहा",
        "helplines": {
            "112": "राष्ट्री� आणीबाणी",
            "181": "महिला हेल्पलाइन",
            "1091": "संकटात सापडलेल्�ा महिला",
            "1098": "चाइल्ड हेल्पलाइन",
            "155260": "सा�બર क्राईम",
            "14567": "ज्�ेष्ठ नागरिक"
        }
    },
    "ur": {
        "title": "نئے سہایک",
        "subtitle": "بھارت کے لیے اے آئی قانونی ام�ا�",
        "select_lang": "🌐 زبان منتخب کریں",
        "emergency": "🚨 ہن�امی ہیلپ لائنز",
        "online": "سسٹم کی حیثیت: آن لائن 🟢",
        "offline": "سسٹم کی حیثیت: آف لائن 🔴",
        "welcome": "نئے سہایک میں خوش آم�ی�",
        "tagline": "بھارتی قانون سے متعلق کوئی بھی قانونی سوال پوچھیں، اور میں اپنی مشورہ سختی سے سرکاری قوانین اور �فعات پر مبنی کروں �ا۔",
        "input_placeholder": "مثال کے طور پر، ا�ر مجھے وارنٹ کے بغیر �رفتار کیا جاتا ہے تو میرے حقوق کیا ہیں؟",
        "spinner": "قانونی فریم ورک کا تجزیہ کیا جا رہا ہے...",
        "sources": "قانونی ذرائع �یکھیں",
        "helplines": {
            "112": "قومی ایمرجنسی",
            "181": "خواتین کی ہیلپ لائن",
            "1091": "پریشانی میں خواتین",
            "1098": "چائلڈ ہیلپ لائن",
            "155260": "سائبر کرائم",
            "14567": "بزر� شہری"
        }
    },
    "gu": {
        "title": "ન્�ા� સહા�ક",
        "subtitle": "ભારત માટે AI કાનૂની સહા�",
        "select_lang": "🌐 ભાષા પસંદ કરો",
        "emergency": "🚨 ઇમરજન્સી હેલ્પલાઇન્સ",
        "online": "સિસ્ટમ સ્થિતિ: ઓનલાઇન 🟢",
        "offline": "સિસ્ટમ સ્થિતિ: ઓફલાઇન 🔴",
        "welcome": "ન્�ા� સહા�કમાં આપનું સ્વાગત છે",
        "tagline": "ભારતી� કા�દાને લગતી કોઈપણ કાનૂની પૂછપરછ પૂછો, અને હું મારી સલાહ સત્તાવાર કા�દાઓ અને કલમો પર સખત રીતે આધારિત કરીશ.",
        "input_placeholder": "દા.ત., જો વોરંટ વિના મારી ધરપકડ કરવામાં આવે તો મારા અધિકારો શું છે?",
        "spinner": "કાનૂની માળખાનું વિશ્લેષણ કરી રહ્�ું છે...",
        "sources": "કાનૂની સ્ત્રોતો જુઓ",
        "helplines": {
            "112": "રાષ્ટ્રી� કટોકટી",
            "181": "મહિલા હેલ્પલાઈન",
            "1091": "તકલીફમાં મહિલાઓ",
            "1098": "ચાઇલ્ડ હેલ્પલાઇન",
            "155260": "સા�બર ક્રાઈમ",
            "14567": "વરિષ્ઠ નાગરિક"
        }
    },
    "kn": {
        "title": "ನ್�ಾ�್ ಸಹಾ�ಕ್",
        "subtitle": "ಭಾರತಕ್ಕೆ AI ಕಾನೂನು ನೆರವು",
        "select_lang": "🌐 ಭಾಷೆ�ನ್ನು ಆ�್ಕೆಮಾಡಿ",
        "emergency": "🚨 ತುರ್ತು ಸಹಾ�ವಾಣಿಗಳು",
        "online": "ಸಿಸ್ಟಂ ಸ್ಥಿತಿ: ಆನ್‌ಲೈನ್ 🟢",
        "offline": "ಸಿಸ್ಟಂ ಸ್ಥಿತಿ: ಆಫ್‌ಲೈನ್ 🔴",
        "welcome": "ನ್�ಾ�್ ಸಹಾ�ಕ್ ಅವರಿಗೆ ಸ್ವಾಗತ",
        "tagline": "ಭಾರತೀ� ಕಾನೂನಿಗೆ ಸಂಬಂಧಿಸಿದ �ಾವುದೇ ಕಾನೂನು ಪ್ರಶ್ನೆ�ನ್ನು ಕೇಳಿ, ಮತ್ತು ನಾನು ಅಧಿಕೃತ ಕಾ�ಿದೆಗಳು ಮತ್ತು ವಿಭಾಗಗಳ ಮೇಲೆ ನನ್ನ ಸಲಹೆ�ನ್ನು ಕಟ್ಟುನಿಟ್ಟಾಗಿ ಆಧರಿಸಿರುತ್ತೇನೆ.",
        "input_placeholder": "ಉದಾ., ವಾರಂಟ್ ಇಲ್ಲದೆ ನನ್ನನ್ನು ಬಂಧಿಸಿದರೆ ನನ್ನ ಹಕ್ಕುಗಳೇನು?",
        "spinner": "ಕಾನೂನು ಚೌಕಟ್ಟನ್ನು ವಿಶ್ಲೇಷಿಸಲಾಗುತ್ತಿದೆ...",
        "sources": "ಕಾನೂನು ಮೂಲಗಳನ್ನು ವೀಕ್ಷಿಸಿ",
        "helplines": {
            "112": "ರಾಷ್ಟ್ರೀ� ತುರ್ತು ಪರಿಸ್ಥಿತಿ",
            "181": "ಮಹಿಳಾ ಸಹಾ�ವಾಣಿ",
            "1091": "ಸಂಕಷ್ಟದಲ್ಲಿರುವ ಮಹಿಳೆ�ರು",
            "1098": "ಮಕ್ಕಳ ಸಹಾ�ವಾಣಿ",
            "155260": "ಸೈಬರ್ ಅಪರಾಧ",
            "14567": "ಹಿರಿ� ನಾಗರಿಕ"
        }
    },
    "or": {
        "title": "Nyay Sahayak",
        "subtitle": "ଭାରତ ପାଇଁ AI ଆଇନଗତ ସହାୟତା",
        "select_lang": "🌐 ଭାଷା ଚୟନ କରନ୍ତୁ",
        "emergency": "🚨 ଜରୁରୀକାଳୀନ ହେଲ୍ପଲାଇନ",
        "online": "ସିଷ୍ଟମ୍ ସ୍ଥିତି: ଅନଲାଇନ୍ 🟢",
        "offline": "ସିଷ୍ଟମ୍ ସ୍ଥିତି: ଅଫଲାଇନ୍ 🔴",
        "welcome": "Nyay Sahayak କୁ ସ୍ୱାଗତ",
        "tagline": "ଭାରତୀୟ ଆଇନ ସହିତ ଜଡିତ କୌଣସି ଆଇନଗତ ପ୍ରଶ୍ନ ପଚାରନ୍ତୁ, ଏବଂ ମୁଁ ସରକାରୀ କାର୍�୍ୟ ଏବଂ ବିଭାગ ଉପରେ ମୋର ପରାମର୍ଶକୁ କଠୋર ଭାବରେ ଆଧାର କରିବି |",
        "input_placeholder": "�ଥା, �ଦି ମୁଁ ବିନା ୱାରେଣ୍ଟରେ ଗିରଫ ହୁଏ ମୋର ଅଧିକାର କ’ଣ?",
        "spinner": "ଆଇନଗତ ଢାଞ୍ଚା ବିଶ୍ଳେଷଣ ...",
        "sources": "ଆଇନଗତ ଉତ୍ସଗୁଡିକ ଦେଖନ୍ତୁ",
        "helplines": {
            "112": "ଜାତୀୟ ଜରୁରୀକାଳୀନ ପରିସ୍ଥିତି",
            "181": "ମହିଳା ହେଲ୍ପଲਾਈନ",
            "1091": "ଦୁଃଖରେ ଥିବା ମହିଳାମାନେ",
            "1098": "ଶିଶು ହେଲ୍ପଲਾਈନ",
            "155260": "ସାଇବର ଅପରାଧ",
            "14567": "ବରିଷ୍ଠ ନାଗରିକ"
        }
    },
    "ml": {
        "title": "ന്�ാ�് സഹാ�ക്",
        "subtitle": "ഇന്ത്��്ക്കുള്ള AI നി�മസഹാ�ം",
        "select_lang": "🌐 ഭാഷ തിരഞ്ഞെടുക്കുക",
        "emergency": "🚨 എമർജൻസി ഹെൽപ്പ് ലൈനുകൾ",
        "online": "സിസ്റ്റം നില: ഓൺലൈൻ 🟢",
        "offline": "സിസ്റ്റം നില: ഓഫ്‌ലൈൻ 🔴",
        "welcome": "ന്�ാ�് സഹാ�ക്ക് സ്വാഗതം",
        "tagline": "ഇന്ത്�ൻ നി�മവുമാ�ി ബന്ധപ്പെട്ട ഏത് നി�മപരമാ� ചോദ്�വും ചോദിക്കുക, ഔദ്�ോഗിക നി�മങ്ങളിലും വകുപ്പുകളിലും ഞാൻ എൻ്റെ ഉപദേശം കർശനമാ�ി അടിസ്ഥാനമാക്കി�ുള്ളതാണ്.",
        "input_placeholder": "ഉദാ., വാറൻ്റില്ലാതെ എന്നെ അറസ്റ്റ് ചെ�്താൽ എൻ്റെ അവകാശങ്ങൾ എന്തൊക്കെ�ാണ്?",
        "spinner": "നി�മ ചട്ടക്കൂട് വിശകലനം ചെ�്�ുന്നു...",
        "sources": "നി�മപരമാ� ഉറവിടങ്ങൾ കാണുക",
        "helplines": {
            "112": "ദേശീ� അടി�ന്തരാവസ്ഥ",
            "181": "വനിതാ ഹെൽപ്പ് ലൈൻ",
            "1091": "ദുരിതത്തിൽ സ്ത്രീകൾ",
            "1098": "ചൈൽഡ് ഹെൽപ്പ് ലൈൻ",
            "155260": "സൈബർ ക്രൈം",
            "14567": "മുതിർന്ന പൗരൻ"
        }
    },
    "pa": {
        "title": "ਨ੍�ਾ� ਸਹਾਇਕ",
        "subtitle": "ਭਾਰਤ ਲਈ AI ਕਾਨੂੰਨੀ ਸਹਾਇਤਾ",
        "select_lang": "🌐 ਭਾਸ਼ਾ ਚੁਣੋ",
        "emergency": "🚨 ਐਮਰਜੈਂਸੀ ਹੈਲਪਲਾਈਨਜ਼",
        "online": "ਸਿਸਟਮ ਸਥਿਤੀ: ਔਨਲਾਈਨ 🟢",
        "offline": "ਸਿਸਟਮ ਸਥਿਤੀ: ਔਫਲਾਈਨ 🔴",
        "welcome": "ਨਿਆਏ ਸਹਾਇਕ ਵਿੱਚ ਤੁਹਾਡਾ ਸੁਆਗਤ ਹੈ",
        "tagline": "ਭਾਰਤੀ ਕਾਨੂੰਨ ਨਾਲ ਸਬੰਧਤ ਕੋਈ ਵੀ ਕਾਨੂੰਨੀ ਸਵਾਲ ਪੁੱਛੋ, ਅਤੇ ਮੈਂ ਅਧਿਕਾਰਤ ਐਕਟਾਂ ਅਤੇ ਧਾਰਾਵਾਂ 'ਤੇ ਆਪਣੀ ਸਲਾਹ ਨੂੰ ਸਖਤੀ ਨਾਲ ਆਧਾਰ ਬਣਾਵਾਂਗਾ।",
        "input_placeholder": "ਉਦਾਹਰਨ ਲਈ, ਜੇਕਰ ਮੈਨੂੰ ਬਿਨਾਂ ਵਾਰੰਟ ਦੇ ਗ੍ਰਿਫਤਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਤਾਂ ਮੇਰੇ ਅਧਿਕਾਰ ਕੀ ਹਨ?",
        "spinner": "ਕਾਨੂੰਨੀ ਢਾਂਚੇ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕੀਤਾ ਜਾ ਰਿਹਾ ਹੈ...",
        "sources": "ਕਾਨੂੰਨੀ ਸਰੋਤ ਵੇਖੋ",
        "helplines": {
            "112": "ਰਾਸ਼ਟਰੀ ਐਮਰਜੈਂਸੀ",
            "181": "ਮਹਿਲਾ ਹੈਲਪਲਾਈਨ",
            "1091": "ਮੁਸੀਬਤ ਵਿੱਚ ਔਰਤਾਂ",
            "1098": "ਚਾਈਲਡ ਹੈਲਪਲਾਈਨ",
            "155260": "ਸਾਈਬਰ ਅਪਰਾਧ",
            "14567": "ਸੀਨੀਅਰ ਸਿਟੀਜ਼ਨ"
        }
    }
}�கள��",
        "online": "கணினி நில��: ஆன��ல��ன�� 🟢",
        "offline": "கணினி நில��: ஆஃப��ல��ன�� 🔴",
        "welcome": "நி�ா� சகா�க��கிற��க�� வரவ��ற��கிற��ம��",
        "tagline": "இந��தி�ச�� சட��டம�� த��டர��பான எந��தவ��ர�� சட��ட விசாரண��������ம�� க��ள��ங��கள��, எனத�� ஆல��சன����� நான�� அதிகாரப��ப��ர��వ சட��டங��கள�� மற��ற��ம�� பிரிவ��களின�� அடிப��பட���ில�� கண��டிப��பாக வழங��க��வ��ன��.",
        "input_placeholder": "உதாரணமாக, வாரண��ட�� இல��லாமல�� நான�� க��த�� ச������ப��பட��டால�� எனத�� உரிம��கள�� என��ன?",
        "spinner": "சட��டக�� கட��டம��ப��ப�� ஆ���வ�� ச�����கிறத��...",
        "sources": "சட��ட ஆதாரங��கள��க�� காண��க",
        "helplines": {
            "112": "த��சி� அவசரநில��",
            "181": "ப��ண��கள�� உதவி எண��",
            "1091": "த��ன��பத��தில�� உள��ள ப��ண��கள��",
            "1098": "க��ழந��த��கள�� உதவி எண��",
            "155260": "ச��பர�� க��ற��றம��",
            "14567": "ம��த��த க��டிமக��கள��"
        }
    },
    "te": {
        "title": "న్�ా� సహా�క్",
        "subtitle": "భారతదేశం కోసం AI చట్టపరమైన సహా�ం",
        "select_lang": "🌐 భాషను ఎంచుకోండి",
        "emergency": "🚨 అత్�వసర హెల్ప్‌లైన్‌లు",
        "online": "సిస్టమ్ స్థితి: ఆన్‌లైన్ 🟢",
        "offline": "సిస్టమ్ స్థితి: ఆఫ్లైన్ 🔴",
        "welcome": "న్�ా� సహా�క్‌కు స్వాగతం",
        "tagline": "భారతీ� చట్టానికి సంబంధించిన ఏదైనా చట్టపరమైన ప్రశ్నను అడగండి మరి�ు నేను ఖచ్చితంగా అధికారిక చట్టాలు మరి�ు సెక్షన్ల ఆధారంగా నా సలహాను అందిస్తాను.",
        "input_placeholder": "ఉదాహరణకు, వారెంట్ లేకుండా నన్ను అరెస్టు చేస్తే నా హక్కులు ఏమిటి?",
        "spinner": "చట్టపరమైన ఫ్రేమ్‌వర్క్‌ను విశ్లేషిస్తోంది...",
        "sources": "చట్టపరమైన మూలాలను వీక్షించండి",
        "helplines": {
            "112": "జాతీ� అత్�వసర పరిస్థితి",
            "181": "మహిళల హెల్ప్‌లైన్",
            "1091": "కష్టాల్లో ఉన్న మహిళలు",
            "1098": "చైల్డ్ హెల్ప్‌లైన్",
            "155260": "సైబర్ క్రైమ్",
            "14567": "సీని�ర్ సిటిజన్"
        }
    }
}

def get_ui_text(key, lang_code):
    return UI_TRANSLATIONS.get(lang_code, UI_TRANSLATIONS["en"]).get(key, UI_TRANSLATIONS["en"][key])

def check_backend_health():
    try:
        res = requests.get(f"{BACKEND_URL}/health", timeout=3)
        return res.status_code == 200
    except:
        return False

with st.sidebar:
    # Initialize language from session state or default to English
    if "selected_lang" not in st.session_state:
        st.session_state.selected_lang = "English"
    
    # 1. Language selection at the VERY TOP to ensure sync
    selected_lang_name = st.selectbox(
        "🌐 Language / भाषा / ভাষা", 
        options=list(LANGUAGES.keys()),
        index=list(LANGUAGES.keys()).index(st.session_state.selected_lang)
    )
    st.session_state.selected_lang = selected_lang_name
    selected_lang_code = LANGUAGES[selected_lang_name]
    
    st.markdown("---")
    
    # 2. Now everything uses the current selected_lang_code
    st.title(f"⚖️ {get_ui_text('title', selected_lang_code)}")
    st.subheader(get_ui_text('subtitle', selected_lang_code))
    
    st.markdown("---")
    st.markdown(f"### {get_ui_text('emergency', selected_lang_code)}")
    
    # 3. Dynamic Helplines from Translation Dictionary
    helplines = UI_TRANSLATIONS.get(selected_lang_code, UI_TRANSLATIONS["en"]).get("helplines", UI_TRANSLATIONS["en"]["helplines"])
    for number, label in helplines.items():
        st.markdown(f"- **{number}** - {label}")
    
    st.markdown("---")
    if check_backend_health():
        st.success(get_ui_text('online', selected_lang_code))
    else:
        st.error(get_ui_text('offline', selected_lang_code))
        st.warning(f"Ensure the FastAPI backend is running at {BACKEND_URL}")

st.title(get_ui_text('welcome', selected_lang_code))
st.markdown(get_ui_text('tagline', selected_lang_code))

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "sources" in msg and msg["sources"]:
            with st.expander(get_ui_text('sources', selected_lang_code)):
                for s in msg["sources"]:
                    st.markdown(f"- **{s.get('title', 'Unknown')}** ({s.get('source', '')})")

query = st.chat_input(get_ui_text('input_placeholder', selected_lang_code))

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)
    
    with st.chat_message("assistant"):
        with st.spinner(get_ui_text('spinner', selected_lang_code)):
            try:
                payload = {"query": query, "language": selected_lang_code}
                res = requests.post(f"{BACKEND_URL}/chat", json=payload)
                if res.status_code == 200:
                    data = res.json()
                    answer = data.get("answer", "No answer provided.")
                    sources = data.get("sources", [])
                    st.markdown(answer)
                    if sources:
                        with st.expander(get_ui_text('sources', selected_lang_code)):
                            for s in sources:
                                st.markdown(f"- **{s.get('title', 'Unknown')}** ({s.get('source', '')})")
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": answer,
                        "sources": sources
                    })
                else:
                    st.error(f"Error from backend: {res.text}")
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to the backend server. Please make sure it is running.")
            except Exception as e:
                st.error(f"An error occurred: {e}")
