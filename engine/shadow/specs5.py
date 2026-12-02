from specs1 import F
SPECS={
'ank12_kevat':dict(hot=['केवट','शर्त','पैर','चरण','नाव','लकड़ी','पत्थर','गंगा','श्रीराम','मुस्कुराए','पार'],h1='नाव से पहले केवट ने',h2='क्या शर्त रखी?',h3='Ramayan ke Ankahe Patra #12',scenes=[
 dict(k='face',who='kev',sky='dawn',land='river',y=1300,emo=dict(smile=0.5)),
 dict(k='two',who=['ram','lak2'],sky='dusk',land='river',title='गंगा किनारे श्रीराम',ts=95,emo=[dict(smile=0.3),dict(smile=0.2)]),
 dict(k='face',who='kev',sky='gold',land='river',y=1290,title='केवट की बात',ts=105,emo=dict(brow=0.15,smile=0.3)),
 dict(k='cards',sky='purple',land='river',items=[['नाव','है लकड़ी की'],['डर','कहीं बदल न जाए']],cy=800,title='केवट का डर'),
 dict(k='two',who=['kev','ram'],sky='ember',land='river',title='पहले पैर धोने दो',ts=100,shake=0.9,fl=1.2,emo=[dict(smile=0.4),dict(smile=0.3)]),
 dict(k='two',who=['ram','kev'],sky='gold',land='river',rays=1000,title='प्रेम के चरण',ts=105,emo=[dict(smile=0.7),dict(tear=1,smile=0.7)]),
 F('जय श्रीराम','कमेंट में लिखें',land='river')]),
'kum12_maya':dict(hot=['मायापुरी','माया','सात','पुरियों','शक्तिपीठ','सती','हृदय','नाभि','गिरी','कुंभ','दर्शन','हरिद्वार'],h1='हरिद्वार को मायापुरी',h2='क्यों कहते हैं?',h3='Kumbh Series #12',scenes=[
 dict(k='face',who='devi',sky='dusk',land='temple',y=1300,emo=dict(smile=0.4)),
 dict(k='cards',sky='purple',items=[['सप्तपुरी','मोक्ष देने वाली सात पुरियाँ'],['हरिद्वार','यानी मायापुरी']],cy=800,title='सात पवित्र पुरियाँ'),
 dict(k='face',who='devi',sky='gold',land='temple',rays=900,y=1300,title='माया देवी मंदिर',ts=105,emo=dict(smile=0.5)),
 dict(k='trish',sky='night',title='सिद्ध शक्तिपीठ',ts=110),
 dict(k='face',who='devi',sky='ember',y=1300,title='सती माँ का हृदय',ts=105,shake=1.0,fl=1.2,emo=dict(tear=1,smile=0)),
 dict(k='crowd',who=['sadhu','naga','devi','urm'],sky='gold',land='ghat',title='कुंभ के भक्त',ts=105),
 F('जय माता दी','कमेंट में लिखें',land='ghat')]),
'jyo12_mahakal':dict(hot=['ग्वाले','पत्थर','महाकाल','श्रीकर','चंद्रसेन','उज्जैन','शिव','महादेव','शत्रु','पुकार','प्रकट','विराज'],h1='ग्वाले के पत्थर से',h2='महाकाल कैसे प्रकट?',h3='Jyotirling Yatra #12',scenes=[
 dict(k='face',who='boy',sky='dawn',land='river',y=1300,emo=dict(smile=0.7)),
 dict(k='face',who='kar',sky='gold',land='temple',y=1290,title='राजा चंद्रसेन',ts=105,emo=dict(smile=0.4)),
 dict(k='lingam',sky='dawn',title='पत्थर में शिव',ts=105),
 dict(k='crowd',who=['bhm','rav10','dak','kum'],sky='ember',title='शत्रुओं का हमला',ts=105,shake=0.6),
 dict(k='lingam',sky='purple',rays=1200,title='महाकाल प्रकट!',ts=110,shake=1.2,fl=1.4),
 dict(k='two',who=['boy','kar'],sky='gold',rays=1100,title='भक्तों की रक्षा',ts=105,emo=[dict(smile=0.8),dict(smile=0.6)]),
 F('महाकालेश्वर','हर हर महादेव',k='lingam',land='river')]),
}
