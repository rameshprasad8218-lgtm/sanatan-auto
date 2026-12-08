from specs1 import F
SPECS={
'ank18_bharat':dict(hot=['भरत','सिंहासन','वनवास','चित्रकूट','वचन','पादुका','नंदीग्राम','तपस्वी','श्रीराम'],h1='भरत 14 साल',h2='सिंहासन पर क्यों नहीं बैठे?',h3='Ramayan ke Ankahe Patra #18',scenes=[
 dict(k='two',who=['lak2','ram'],sky='dusk',land='forest',emo=[dict(smile=0),dict(smile=0.2)]),
 dict(k='face',who='lak2',sky='ember',land='temple',y=1300,title='ननिहाल से लौटे भरत',ts=95,shake=0.6,fl=0.9,emo=dict(smile=0)),
 dict(k='two',who=['lak2','ram'],sky='dawn',land='forest',title='चित्रकूट',ts=115,emo=[dict(smile=0.1),dict(smile=0.3)]),
 dict(k='face',who='ram',sky='dusk',land='forest',y=1300,title='पिता का वचन',ts=110,emo=dict(smile=0.2)),
 dict(k='face',who='lak2',sky='gold',rays=1000,land='temple',y=1300,title='चरण पादुका',ts=115,shake=0.4,fl=0.6,emo=dict(smile=0.3)),
 dict(k='face',who='lak2',sky='night',land='forest',y=1300,title='नंदीग्राम',sub='तपस्वी राजा',sy=560,emo=dict(blink=1,smile=0.3)),
 F('जय श्रीराम','भाई का प्रेम')]),
'kum18_bhasma':dict(hot=['नागा','भस्म','शिव','श्रृंगार','राख','वस्त्र','ठंड','रक्षा','कुंभ'],h1='नागा साधु शरीर पर',h2='भस्म क्यों लगाते हैं?',h3='Kumbh Series #18',scenes=[
 dict(k='face',who='naga',sky='night',land='mount',y=1300,emo=dict(smile=0.2)),
 dict(k='face',who='naga',sky='ember',land='mount',y=1300,title='शिव के उपासक',ts=105,emo=dict(blink=1,smile=0.3)),
 dict(k='lingam',sky='purple',title='शिव का श्रृंगार',ts=105,sub='भस्म',sy=560,ss=110),
 dict(k='yagya',who='naga',sky='ember',title='शरीर = राख',ts=115,shake=0.5,fl=0.8),
 dict(k='face',who='naga',sky='dusk',land='ghat',y=1250,title='भस्म ही वस्त्र',ts=110,emo=dict(smile=0.35)),
 dict(k='face',who='naga',sky='snow',land='snow',y=1250,title='ठंड से रक्षा',ts=110,emo=dict(smile=0.2)),
 F('हर हर महादेव','कमेंट में लिखें',land='ghat')]),
'jyo18_kedar_shitkal':dict(hot=['केदार','केदारनाथ','बर्फ़','कपाट','डोली','ऊखीमठ','ओंकारेश्वर','शीतकालीन','पूजा'],h1='सर्दियों में बाबा केदार की',h2='पूजा कहाँ होती है?',h3='Jyotirling Yatra #18',scenes=[
 dict(k='lingam',sky='snow'),
 dict(k='big',sky='snow',land='snow',title='कपाट बंद',ts=125,shake=0.5,fl=0.8),
 dict(k='crowd',who=['sadhu','gwl','sup'],sky='dawn',land='mount',title='पंचमुखी डोली',ts=105,gap=280),
 dict(k='cards',sky='dusk',land='temple',items=[['ऊखीमठ','ओंकारेश्वर मंदिर']],cy=800),
 dict(k='aarti',sky='night',land='temple',title='शीतकालीन पूजा',ts=105),
 dict(k='hill',sky='gold',rays=760,title='फिर केदारनाथ',ts=110,petals=1),
 F('जय बाबा केदार','कमेंट में लिखें',land='snow')]),
'gita_jayanti':dict(hot=['गीता','अर्जुन','संजय','दिव्य','धृतराष्ट्र','ध्वजा','हनुमान','श्रीकृष्ण','जयंती'],h1='गीता अर्जुन के अलावा',h2='और किसने सुनी थी?',h3='गीता जयंती स्पेशल',scenes=[
 dict(k='two',who=['vis','kar'],sky='gold',rays=1000,land='ground',emo=[dict(smile=0.4),dict(smile=0)]),
 dict(k='face',who='sup',sky='purple',land='temple',y=1300,title='संजय',sub='दिव्य दृष्टि',sy=560,emo=dict(smile=0.3)),
 dict(k='two',who=['sup','dak'],sky='night',land='temple',title='राजा धृतराष्ट्र',ts=100,emo=[dict(smile=0.2),dict(blink=1,smile=0)]),
 dict(k='face',who='han',sky='ember',land='ground',y=1300,title='रथ की ध्वजा पर',ts=100,shake=0.5,fl=0.8,emo=dict(smile=0.4)),
 dict(k='two',who=['vis','han'],sky='gold',rays=1000,title='गीता का ज्ञान',ts=110,emo=[dict(smile=0.5),dict(smile=0.5)]),
 dict(k='om',sky='gold',title='गीता जयंती',ts=120,sub='मोक्षदा एकादशी',sy=560),
 F('जय श्रीकृष्ण','गीता जयंती')]),
}
