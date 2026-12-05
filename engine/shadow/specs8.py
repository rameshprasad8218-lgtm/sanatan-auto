from specs1 import F
SPECS={
'ank15_mandvi':dict(hot=['राम','सीता','विवाह','मांडवी','श्रुतकीर्ति','उर्मिला','भरत','शत्रुघ्न','कुशध्वज','पंचमी'],h1='राम-सीता के साथ',h2='और किसका विवाह हुआ?',h3='Ramayan ke Ankahe Patra #15',scenes=[
 dict(k='two',who=['ram','sita'],sky='gold',rays=1100,land='temple',petals=1),
 dict(k='two',who=['ram','sita'],sky='dawn',land='temple',title='विवाह पंचमी',ts=115,petals=1),
 dict(k='two',who=['lak2','urm'],sky='purple',land='temple',title='लक्ष्मण - उर्मिला',ts=95),
 dict(k='two',who=['kar','ghu'],sky='dusk',land='temple',title='भरत - मांडवी',ts=105,shake=0.4,fl=0.5),
 dict(k='two',who=['lak','tara'],sky='sea',land='temple',title='शत्रुघ्न - श्रुतकीर्ति',ts=82,emo=[dict(smile=0.4),dict(smile=0.5)]),
 dict(k='cards',sky='gold',rays=1100,land='temple',items=[['एक मंडप','चार विवाह']],cy=800,title='मिथिला',shake=0.4,fl=0.6),
 F('जय सियाराम','कमेंट में लिखें',land='temple')]),
'kum15_yog':dict(hot=['कुंभ','गुरु','बृहस्पति','सूर्य','मेष','राशि','बारह','अर्धकुंभ','हरिद्वार'],h1='हरिद्वार कुंभ की तारीख',h2='कौन तय करता है?',h3='Kumbh Series #15',scenes=[
 dict(k='big',sky='night',land='ghat',title='आसमान के ग्रह',ts=110,ty=700),
 dict(k='cards',sky='purple',land='river',items=[['गुरु','कुंभ राशि में']],cy=800,title='पहली शर्त'),
 dict(k='cards',sky='dawn',land='river',items=[['सूर्य','मेष राशि में']],cy=800,title='दूसरी शर्त',shake=0.4,fl=0.6),
 dict(k='kalash',sky='gold',rays=1000,big='कुंभ योग',by=1430,bs2=150),
 dict(k='big',sky='night',land='ghat',title='लगभग 12 साल',ts=115,sub='गुरु का एक चक्र',sy=480),
 dict(k='cards',sky='dusk',land='ghat',items=[['2027','हरिद्वार अर्धकुंभ']],cy=760),
 F('हर हर गंगे','कमेंट में लिखें',land='ghat')]),
'jyo15_kashi':dict(hot=['काशी','विश्वनाथ','मंदिर','अहिल्याबाई','होल्कर','रणजीत','सोना','1780'],h1='काशी विश्वनाथ मंदिर',h2='किस रानी ने बनवाया?',h3='Jyotirling Yatra #15',scenes=[
 dict(k='lingam',sky='night',rays=1100),
 dict(k='big',sky='ember',land='temple',title='कई बार टूटा',ts=110,shake=0.6,fl=0.9),
 dict(k='face',who='ahi',sky='dawn',land='temple',y=1300,title='अहिल्याबाई होल्कर',ts=90,emo=dict(smile=0.35)),
 dict(k='cards',sky='gold',rays=1100,land='temple',items=[['1780','नया मंदिर']],cy=760,shake=0.4,fl=0.6),
 dict(k='big',sky='dusk',land='temple',title='महाराजा रणजीत सिंह',ts=82,sub='शिखर के लिए सोना',sy=480),
 dict(k='big',sky='gold',rays=1100,land='temple',title='स्वर्ण शिखर',ts=120,petals=1),
 F('हर हर महादेव','कमेंट में लिखें',land='temple')]),
}
