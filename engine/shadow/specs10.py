from specs1 import F
SPECS={
'ank17_kaikeyi':dict(hot=['कैकेयी','दशरथ','देवासुर','संग्राम','रथ','वरदान','मंथरा','श्रीराम','वनवास'],h1='कैकेयी ने दशरथ की',h2='जान कैसे बचाई?',h3='Ramayan ke Ankahe Patra #17',scenes=[
 dict(k='two',who=['kai','man'],sky='ember',land='forest',emo=[dict(smile=0),dict(smile=0)]),
 dict(k='two',who=['man','kai'],sky='ember',title='देवासुर संग्राम',ts=95,shake=0.8,fl=1.0),
 dict(k='face',who='kai',sky='dusk',land='temple',y=1300,title='रानी कैकेयी',sub='रथ संभाला',sy=480,emo=dict(smile=0.2)),
 dict(k='two',who=['man','kai'],sky='gold',rays=1100,title='दो वरदान',ts=115,shake=0.4,fl=0.6,emo=[dict(smile=0.35),dict(smile=0.15)]),
 dict(k='face',who='tri',sky='night',land='temple',y=1300,title='दासी मंथरा',ts=105,emo=dict(smile=0)),
 dict(k='two',who=['ram','kai'],sky='dusk',land='forest',title='श्रीराम का वनवास',ts=100,shake=0.5,fl=0.8,emo=[dict(smile=0.1),dict(smile=0)]),
 F('सही या गलत?','कमेंट में बताइए',land='temple')]),
'kum17_gangadwar':dict(hot=['गंगाद्वार','भगीरथ','तपस्या','शिव','जटाओं','हरिद्वार','मैदान','गंगा','द्वार'],h1='हरिद्वार को',h2='गंगाद्वार क्यों कहते हैं?',h3='Kumbh Series #17',scenes=[
 dict(k='hill',sky='dawn'),
 dict(k='face',who='sadhu',sky='night',land='mount',y=1300,title='भगीरथ की तपस्या',ts=95,emo=dict(blink=1,smile=0.3)),
 dict(k='face',who='shv',sky='ember',land='mount',y=1300,title='शिव की जटाएँ',ts=105,shake=0.6,fl=0.9),
 dict(k='hill',sky='sea',title='पहाड़ों से बहती धारा',ts=90),
 dict(k='big',sky='day',title='पहली बार मैदान में',ts=95,shake=0.5,fl=0.8),
 dict(k='hill',sky='gold',rays=760,title='गंगाद्वार',ts=120,petals=1),
 F('हर हर गंगे','कमेंट में लिखें',land='mount')]),
'jyo17_omkar_chaupad':dict(hot=['ओंकारेश्वर','चौपड़','शिव','पार्वती','शयन','आरती','पट','पासे','गर्भगृह'],h1='ओंकारेश्वर में रात को',h2='चौपड़ क्यों सजती है?',h3='Jyotirling Yatra #17',scenes=[
 dict(k='om',sky='night'),
 dict(k='two',who=['shv','devi'],sky='night',land='temple',title='शिव और पार्वती',ts=95,emo=[dict(smile=0.4),dict(smile=0.4)]),
 dict(k='two',who=['shv','devi'],sky='purple',land='temple',title='चौपड़ का खेल',ts=100,shake=0.4,fl=0.6,emo=[dict(smile=0.5),dict(smile=0.5)]),
 dict(k='cards',sky='dusk',land='temple',items=[['शयन आरती','चौपड़ बिछाई जाती है']],cy=800),
 dict(k='lingam',sky='night',title='पट बंद',ts=115,shake=0.5,fl=0.7),
 dict(k='lingam',sky='gold',rays=1100,title='बिखरे पासे',ts=115,petals=1),
 F('हर हर महादेव','कमेंट में लिखें',land='temple')]),
}
