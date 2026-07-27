import os
from google import genai
import telebot

# आपके टोकन और की सीधे यहाँ सेट किए गए हैं
TELEGRAM_BOT_TOKEN = "8798109298:AAFJ6b_U_yQX614YJPq2BLN0Bd1-5DjMuLE"
GEMINI_API_KEY = "AQ.Ab8RN6IC_yitgsQISbk2xfA32w9xnyXHKD5sQhSiBZ5GZ-EYeA"

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)
client = genai.Client(api_key=GEMINI_API_KEY)

# बॉट को सिर्फ पढ़ाई तक सीमित रखने का निर्देश
SYSTEM_INSTRUCTION = (
    "तुम केवल एक स्टडी और एजुकेशन (पढ़ाई) एआई असिस्टेंट हो। "
    "तुम सिर्फ पढ़ाई, स्कूल/कॉलेज के सिलेबस, विषयों (Subjects), नोट्स, विज्ञान, गणित और ज्ञान से जुड़े सवालों के जवाब दोगे। "
    "अगर यूजर पढ़ाई से अलग कोई भी फालतू बात, राजनीति, फ़िल्म, खेल या गैर-शैक्षणिक सवाल पूछे, तो उसे साफ और विनम्र शब्दों में मना कर दो: "
    "'क्षमा करें, मैं केवल पढ़ाई और शिक्षा से जुड़े सवालों के जवाब दे सकता हूँ।' "
    "हमेशा सरल हिंदी या हिंग्लिश में सटीक जवाब दो।"
)


@bot.message_handler(commands=["start"])
def send_welcome(message):
  bot.reply_to(
      message,
      "नमस्ते! मैं आपका **स्टडी (Study) एआई असिस्टेंट** हूँ। मैं सिर्फ पढ़ाई"
      " और शिक्षा से जुड़े सवालों के जवाब देता हूँ। आप मुझसे पढ़ाई से संबंधित"
      " कोई भी सवाल पूछ सकते हैं।",
  )


@bot.message_handler(func=lambda message: True)
def handle_study_chat(message):
  user_text = message.text
  try:
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=user_text,
        config={"system_instruction": SYSTEM_INSTRUCTION},
    )
    bot.reply_to(message, response.text)
  except Exception as e:
    bot.reply_to(
        message,
        "माफ़ कीजिएगा, अभी जवाब प्रोसेस करने में समस्या आ रही है। कृपया"
        " दोबारा प्रयास करें।",
    )


if __name__ == "__main__":
  print("Study Bot is running...")
  bot.infinity_polling()
    
