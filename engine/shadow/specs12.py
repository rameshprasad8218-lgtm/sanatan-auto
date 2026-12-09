from specs1 import F
SPECS={
'ank19_shatrughan':dict(hot=['शत्रुघ्न','मथुरा','लवणासुर','त्रिशूल','यमुना','बाण','मधुपुरी','श्रीराम','अंत'],h1='श्रीराम के किस भाई ने',h2='मथुरा नगरी बसाई?',h3='Ramayan ke Ankahe Patra #19',scenes=[
 dict(k='two',who=['shat','ram'],sky='dusk',land='forest',emo=[dict(smile=0.2),dict(smile=0.3)]),
 dict(k='face',who='bhm',sky='ember',land='river',y=1300,title='लवणासुर',ts=120,sub='यमुना किनारे',sy=560,emo=dict(smile=0)),
 dict(k='trish',sky='purple',title='अजेय त्रिशूल',ts=115),
 dict(k='two',who=['ram','shat'],sky='dawn',land='temple',title='श्रीराम का आदेश',ts=105,emo=[dict(smile=0.3),dict(smile=0.1)]),
 dict(k='face',who='shat',sky='ember',land='river',y=1300,title='दिव्य बाण',ts=125,shake=0.5,fl=0.8,emo=dict(smile=0)),
 dict(k='hill',sky='gold',rays=760,title='मधुपुरी',ts=115,sub='= मथुरा',sy=560,petals=1),
 F('जय श्रीराम','वीर शत्रुघ्न')]),
'kum19_amrit':dict(hot=['शाही','अमृत','स्नान','अखाड़ों','प्रयागराज','फ़ारसी','मंथन','कुंभ','गंगे'],h1='शाही स्नान को अब',h2='अमृत स्नान क्यों कहते हैं?',h3='Kumbh Series #19',scenes=[
 dict(k='crowd',who=['naga','sadhu','naga'],sky='dawn',land='ghat',y=1250,gap=300),
 dict(k='face',who='naga',sky='dusk',land='ghat',y=1250,title='शाही स्नान',ts=120,emo=dict(smile=0.3)),
 dict(k='big',sky='night',land='river',title='प्रयागराज महाकुंभ',ts=95,big='2025',by=1000,bs2=260),
 dict(k='face',who='sadhu',sky='purple',land='temple',y=1300,title='संतों की बात',ts=110,sub='शाही = फ़ारसी शब्द',sy=560,ss=80,emo=dict(smile=0.2)),
 dict(k='kalash',sky='gold',rays=1000,title='समुद्र मंथन का अमृत',ts=100,shake=0.5,fl=0.8),
 dict(k='cards',sky='dawn',land='ghat',items=[['अमृत स्नान','नया नाम']],cy=820),
 F('हर हर गंगे','कमेंट में लिखें',land='ghat')]),
'jyo19_srisailam':dict(hot=['ज्योतिर्लिंग','शक्तिपीठ','श्रीशैलम','मल्लिकार्जुन','भ्रमरांबा','अरुणासुर','भौंरों','छह','महादेव'],h1='किस ज्योतिर्लिंग के साथ',h2='शक्तिपीठ भी विराजता है?',h3='Jyotirling Yatra #19',scenes=[
 dict(k='lingam',sky='purple'),
 dict(k='hill',sky='dusk',title='श्रीशैलम',ts=125,sub='आंध्र प्रदेश',sy=560),
 dict(k='cards',sky='night',land='temple',items=[['मल्लिकार्जुन','ज्योतिर्लिंग'],['भ्रमरांबा','शक्तिपीठ']],cy=700),
 dict(k='face',who='bhm',sky='ember',land='mount',y=1300,title='अरुणासुर',ts=120,sub='2 या 4 पैर वाला नहीं',sy=560,ss=80,emo=dict(smile=0)),
 dict(k='face',who='devi',sky='purple',land='mount',y=1300,title='भ्रमर रूप',ts=120,sub='6 पैर वाले भौंरे',sy=560,ss=80,emo=dict(smile=0.3)),
 dict(k='face',who='devi',sky='ember',rays=1000,land='temple',y=1300,title='असुर का अंत',ts=120,shake=0.5,fl=0.8,emo=dict(smile=0.4)),
 F('हर हर महादेव','कमेंट में लिखें')]),
}
