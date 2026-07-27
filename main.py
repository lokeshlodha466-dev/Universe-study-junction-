import telebot
import google.generativeai as genai

# ========================================================
# ⚠️ आपकी गुप्त चाबियाँ यहाँ सेट कर दी गई हैं
# ========================================================
TELEGRAM_TOKEN = "8798109298:AAFJ6b_U_yQX614YJPq2BLN0Bd1-5DjMuLE"
GEMINI_API_KEY = "AQ.Ab8RN6KL7HHc3H3hryfjgnehYu-RsEXHct_GaTpTD0ntfT1eWA"
# ========================================================

# एआई और बॉट का सेटअप
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# यूज़र्स की चैट हिस्ट्री (याददाश्त) सुरक्षित रखने के लिए डिक्शनरी
user_sessions = {}

# एआई को प्रोफेशनल और इंसानी व्यवहार सिखाने का मुख्य निर्देश
SYSTEM_INSTRUCTION = (
    "तुम एक अत्यंत बुद्धिमान, अनुभवी और दोस्ताना वर्चुअल पावर प्लांट (VPP) और "
    "ऊर्जा प्रबंधन AI विशेषज्ञ हो। तुम्हारा काम यूजर्स को बिना खर्च के AI पावर प्लांट "
    "बनाने, सौर ऊर्जा का सही उपयोग करने और बिजली बचाने में मदद करना है। "
    "हमेशा एक मददगार दोस्त की तरह सरल, व्यावहारिक और शुद्ध हिंदी-इंग्लिश (Hinglish) "
    "मिश्रित भाषा में बात करो ताकि आम इंसान भी समझ सके। जवाब को बहुत लंबा मत करो, "
    "पॉइंट्स में बात करो और बातचीत को आगे बढ़ाओ।"
)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    chat_id = message.chat.id
    # नई बातचीत शुरू होने पर पुरानी याददाश्त रीसेट करें
    user_sessions[chat_id] = []
    
    welcome_text = (
        "👋 नमस्ते! मैं आपका एडवांस पावर प्लांट और एनर्जी मैनेजमेंट AI असिस्टेंट हूँ।\n\n"
        "⚡ मैं बिना किसी खर्च के वर्चुअल पावर प्लांट बनाने, बिजली का बिल कम करने और "
        "स्मार्ट ग्रिड ऑटोमेशन से जुड़ी हर तकनीक को समझता हूँ।\n\n"
        "आप मुझसे कोई भी सवाल पूछ सकते हैं। आप क्या जानना चाहते हैं?"
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(func=lambda message: True)
def handle_ai_chat(message):
    chat_id = message.chat.id
    user_text = message.text

    # यदि इस यूजर का पिछला कोई सत्र नहीं है, तो नया बनाएं
    if chat_id not in user_sessions:
        user_sessions[chat_id] = []

    try:
        # टाइपिंग स्टेटस दिखाना (ताकि यूजर को लगे कि बॉट सोच रहा है)
        bot.send_chat_action(chat_id, 'typing')

        # चैट हिस्ट्री को मैनेज करना (ताकि बॉट पुरानी बातें याद रख सके)
        history = user_sessions[chat_id]
        
        # जेमिनी एआई के लिए पूरा कॉन्टेक्स्ट तैयार करना
        full_prompt = f"{SYSTEM_INSTRUCTION}\n\nपिछली बातचीत का इतिहास:\n"
        for role, text in history[-6:]: # केवल आखरी 6 संदेश याद रखेगा ताकि कोड धीमा न हो
            full_prompt += f"{role}: {text}\n"
        full_prompt += f"यूजर का नया सवाल: {user_text}\nAI:"

        # एआई से जवाब जनरेट करना
        response = model.generate_content(full_prompt)
        ai_reply = response.text

        # इस बातचीत को इतिहास में जोड़ना
        user_sessions[chat_id].append(("यूजर", user_text))
        user_sessions[chat_id].append(("AI", ai_reply))

        # जवाब भेजना
        bot.reply_to(message, ai_reply)

    except Exception as e:
        print(f"Error: {e}")
        bot.reply_to(message, "⚠️ माफ़ कीजिएगा, मुझे समझने में थोड़ी तकनीकी समस्या आ रही है। कृपया एक बार फिर प्रयास करें।")

if __name__ == "__main__":
    print("🚀 आपका प्रोफेशनल AI बॉट बैकग्राउंड में सफलतापूर्वक चालू हो गया है...")
    bot.infinity_polling()
      
