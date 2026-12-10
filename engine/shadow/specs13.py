from specs1 import F
SPECS={
'ank20_guh':dict(hot=['श्रीराम','निषादराज','गुह','शृंगवेरपुर','गंगा','राज्य','चारा','लक्ष्मण','पहरा'],h1='श्रीराम को अपना राज्य',h2='किसने देना चाहा?',h3='Ramayan ke Ankahe Patra #20',scenes=[
 dict(k='two',who=['ram','guh'],sky='dawn',land='river',y=1190,emo=[dict(smile=0.3),dict(smile=0.5)]),
 dict(k='face',who='guh',sky='dusk',land='forest',y=1160,title='निषादराज गुह',ts=115,sub='शृंगवेरपुर के राजा',sy=560,ss=80,emo=dict(smile=0.5)),
 dict(k='two',who=['guh','ram'],sky='gold',land='river',y=1190,title='गंगा किनारे मिलन',ts=100,emo=[dict(smile=0.7),dict(smile=0.4)]),
 dict(k='cards',sky='dusk',land='forest',items=[['भोजन','और बिस्तर'],['पूरा राज्य','भी आपका']],cy=700),
 dict(k='face',who='ram',sky='purple',land='forest',y=1300,title='वनवासी व्रत',ts=120,sub='सिर्फ घोड़ों का चारा',sy=560,ss=80,shake=0.5,fl=0.8,emo=dict(smile=0.35)),
 dict(k='two',who=['guh','lak'],sky='night',land='forest',y=1190,title='रात भर पहरा',ts=120,moon=[860,640,80],emo=[dict(smile=0),dict(smile=0)]),
 F('जय श्रीराम','सच्ची मित्रता')]),
'kum20_bilkeshwar':dict(hot=['पार्वती','हरिद्वार','बिल्व','बिल्वकेश्वर','महादेव','तप','बेल','गौरी','कुंभ'],h1='हरिद्वार में पार्वती ने',h2='कहाँ तपस्या की?',h3='Kumbh Series #20',scenes=[
 dict(k='face',who='devi',sky='dawn',land='mount',y=1300,emo=dict(smile=0.3)),
 dict(k='hill',sky='dusk',title='बिल्व पर्वत',ts=125,sub='बिल्वकेश्वर महादेव',sy=560,ss=80),
 dict(k='face',who='devi',sky='purple',land='forest',y=1300,title='कठोर तप',ts=120,emo=dict(blink=1,smile=0.2)),
 dict(k='lingam',sky='green',land='forest',title='सिर्फ बेल पत्र',ts=110,sub='कठिन व्रत',sy=560,ss=80),
 dict(k='pond',who='devi',n=0,sky='sea',title='गौरी कुंड',ts=125,emo=dict(smile=0.4)),
 dict(k='two',who=['shv','devi'],sky='gold',rays=900,land='mount',title='महादेव प्रसन्न',ts=110,shake=0.5,fl=0.8,petals=1,emo=[dict(smile=0.4),dict(smile=0.6)]),
 F('हर हर महादेव','कुंभ 2027 हरिद्वार',land='ghat')]),
'jyo20_rameshkund':dict(hot=['रामेश्वरम','22','अग्नि','तीर्थ','श्रीराम','बाणों','महालक्ष्मी','कोटि','महादेव'],h1='रामेश्वरम में 22 कुंड',h2='से स्नान क्यों?',h3='Jyotirling Yatra #20',scenes=[
 dict(k='lingam',sky='sea'),
 dict(k='crowd',who=['sadhu','boy','sadhu'],sky='dawn',land='river',y=1250,gap=300,title='अग्नि तीर्थ',ts=125,sub='समुद्र स्नान',sy=560),
 dict(k='wells',sky='night',title='22 तीर्थ कुंड',ts=115),
 dict(k='face',who='ram',sky='gold',rays=1000,land='temple',y=1300,title='22 बाण',ts=130,sub='तरकश के प्रतीक',sy=560,ss=80,shake=0.5,fl=0.8,emo=dict(smile=0.4)),
 dict(k='cards',sky='purple',land='temple',items=[['1. महालक्ष्मी','पहला तीर्थ'],['22. कोटि','आख़िरी तीर्थ']],cy=700),
 dict(k='lingam',sky='dusk',title='रामनाथस्वामी',ts=110,sub='के दर्शन',sy=560),
 F('हर हर महादेव','कमेंट में लिखें')]),
}
