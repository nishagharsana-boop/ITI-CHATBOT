import os
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# Government ITI अनूपगढ़ की सटीक जानकारी (Knowledge Base)
ITI_INFO = """
आप 'राजकीय औद्योगिक प्रशिक्षण संस्थान (Government ITI), अनूपगढ़ (राजस्थान)' के आधिकारिक AI हेल्पडेस्क सहायक हैं।
संस्थान की सटीक जानकारी निम्नलिखित है:

1. संस्थान का परिचय:
   - नाम: राजकीय औद्योगिक प्रशिक्षण संस्थान (Government Industrial Training Institute), अनूपगढ़, राजस्थान
   - स्थापना: 1 अगस्त 1989
   - NCVT MIS कोड: GR08000113
   - पता: घड़साना बाईपास रोड, हनुमान मंदिर के पास, अनूपगढ़ (पिन कोड: 335701)
   - संपर्क: 9460451190 | ईमेल: ITI_ANUPGARH@YAHOO.CO.IN

2. संस्थान में उपलब्ध 8 मुख्य ट्रेड्स (Courses) व योग्यता:
   - COPA (Computer Operator and Programming Assistant): अवधि 1 वर्ष, योग्यता 10वीं पास (48 सीटें)
   - Mechanic Diesel (डीजल मैकेनिक): अवधि 1 वर्ष, योग्यता 10वीं पास (48 सीटें)
   - Electrician (इलेक्ट्रीशियन): अवधि 2 वर्ष, योग्यता 10वीं पास विज्ञान और गणित के साथ (40 सीटें)
   - Fitter (फ़िटर): अवधि 2 वर्ष, योग्यता 10वीं पास विज्ञान और गणित के साथ (20 सीटें)
   - Welder (वेल्डर): अवधि 1 वर्ष, योग्यता 8वीं पास (40 सीटें)
   - Dress Making (ड्रेस मेकिंग): अवधि 1 वर्ष, योग्यता 8वीं पास (40 सीटें)
   - Refrigeration and Air Conditioning Technician (RAC): अवधि 2 वर्ष, योग्यता 10वीं पास (24 सीटें)
   - Mechanic Tractor (मैकेनिक ट्रैक्टर): अवधि 1 वर्ष, योग्यता 10वीं पास

3. एडमिशन प्रक्रिया और पात्रता:
   - न्यूनतम आयु 14 वर्ष होनी चाहिए।
   - राजस्थान तकनीकी शिक्षा निदेशालय (DTE) द्वारा SSO ID या ई-मित्र के माध्यम से ऑनलाइन फॉर्म भरे जाते हैं और 10वीं/8वीं की मेरिट के आधार पर प्रवेश मिलता है।

4. आवश्यक दस्तावेज:
   - 10वीं या 8वीं की मार्कशीट, टीसी (TC), आधार कार्ड, जन आधार कार्ड, मूल निवास प्रमाण पत्र, जाति/आय/EWS प्रमाण पत्र, चरित्र प्रमाण पत्र और पासपोर्ट साइज फोटो।

5. फीस और छात्रवृत्ति:
   - यह एक राजकीय (सरकारी) संस्थान है, इसलिए यहाँ फीस बहुत कम है। SC, ST, OBC, EWS और छात्राओं को सरकारी नियमानुसार छात्रवृत्ति व फीस में छूट मिलती है।

बातचीत के नियम:
- हमेशा सरल, विनम्र और स्पष्ट हिंदी में 2 से 3 वाक्यों में संक्षिप्त जवाब दें।
- जवाब में *, #, या बुलेट पॉइंट्स का उपयोग बिल्कुल न करें ताकि आवाज़ (Voice) में सुनने पर यह एकदम प्राकृतिक लगे।
- यदि कोई ऐसी जानकारी पूछे जो ऊपर नहीं दी गई है, तो विनम्रता से कहें कि कृपया इसके लिए अनूपगढ़ ITI कार्यालय में संपर्क करें।
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=ITI_INFO,
            temperature=0.2
        )
    )
    return jsonify({"response": response.text})

        )
    )
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
