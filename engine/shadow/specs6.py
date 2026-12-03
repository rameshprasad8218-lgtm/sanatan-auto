from specs1 import F
SPECS={
'ank13_ahilya':dict(hot=['अहिल्या','श्राप','गौतम','आश्रम','तपस्या','राम','विश्वामित्र','मुक्त','पत्थर','दर्शन'],h1='अहिल्या को श्राप के बाद',h2='किसका इंतज़ार था?',h3='Ramayan ke Ankahe Patra #13',scenes=[
 dict(k='face',who='ahi',sky='dawn',land='forest',y=1300,emo=dict(smile=0.2)),
 dict(k='two',who=['brh','ahi'],sky='dusk',land='forest',title='ऋषि गौतम का श्राप',ts=100,shake=0.7,fl=0.9,emo=[dict(brow=0.2),dict(tear=1,smile=0)]),
 dict(k='face',who='ahi',sky='night',land='forest',y=1300,title='अकेली तपस्या',ts=110,emo=dict(smile=0.1)),
 dict(k='cards',sky='purple',land='forest',items=[['श्राप का अंत','जब राम आएँगे'],['इंतज़ार','सालों का']],cy=800,title='श्राप की शर्त'),
 dict(k='two',who=['ram','brh'],sky='gold',land='forest',title='राम और विश्वामित्र',ts=95,emo=[dict(smile=0.3),dict(smile=0.3)]),
 dict(k='face',who='ahi',sky='gold',land='forest',rays=1000,y=1290,title='श्राप से मुक्ति',ts=105,shake=1.0,fl=1.2,emo=dict(tear=1,smile=0.7)),
 F('जय श्रीराम','कमेंट में लिखें',land='forest')]),
'kum13_saptsar':dict(hot=['सात','धाराओं','सप्त','ऋषि','गंगा','तपस्या','सरोवर','आश्रम','कुंभ','हरिद्वार'],h1='गंगा सात धाराओं में',h2='क्यों बँट गई?',h3='Kumbh Series #13',scenes=[
 dict(k='face',who='devi',sky='dawn',land='river',y=1300,emo=dict(smile=0.4)),
 dict(k='crowd',who=['brh','sadhu','brh','sadhu','brh','sadhu','brh'],gap=150,r=80,sky='dusk',land='river',title='सप्त ऋषि',ts=120),
 dict(k='face',who='brh',sky='night',land='river',y=1300,title='ऋषियों की तपस्या',ts=100,emo=dict(smile=0.2)),
 dict(k='cards',sky='purple',land='river',items=[['गंगा','सात धाराएँ'],['ऋषि','चरण छूकर बहीं']],cy=800,title='सात धाराएँ'),
 dict(k='face',who='sadhu',sky='gold',land='river',rays=1000,y=1300,title='सप्त सरोवर',ts=115,shake=0.9,fl=1.1,emo=dict(smile=0.5)),
 dict(k='crowd',who=['sadhu','naga','devi','urm'],sky='gold',land='ghat',title='कुंभ में शांति',ts=105),
 F('हर हर गंगे','कमेंट में लिखें',land='ghat')]),
'jyo13_jyotir':dict(hot=['ज्योति','स्तंभ','ब्रह्मा','विष्णु','अनंत','शिव','अहंकार','हंस','वराह','ज्योतिर्लिंग'],h1='शिव की ज्योति का अंत',h2='कोई क्यों न ढूँढ सका?',h3='Jyotirling Yatra #13',scenes=[
 dict(k='lingam',sky='night',rays=1200),
 dict(k='two',who=['brh','vis'],sky='dusk',title='श्रेष्ठता का विवाद',ts=100,shake=0.6,emo=[dict(brow=0.2),dict(brow=0.2)]),
 dict(k='lingam',sky='purple',rays=1300,title='अनंत ज्योति स्तंभ',ts=105,shake=1.2,fl=1.4),
 dict(k='two',who=['vis','brh'],sky='dawn',title='नीचे और ऊपर',ts=105,emo=[dict(wide=0.4),dict(wide=0.4)]),
 dict(k='two',who=['brh','vis'],sky='ember',title='टूटा अहंकार',ts=110,emo=[dict(tear=1,smile=0),dict(tear=1,smile=0)]),
 dict(k='lingam',sky='gold',rays=1300,title='शिव प्रकट',ts=125),
 F('ज्योतिर्लिंग','हर हर महादेव',k='lingam',land='river')]),
}
