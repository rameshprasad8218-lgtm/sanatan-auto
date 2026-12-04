from specs1 import F
SPECS={
'ank14_maricha':dict(hot=['मारीच','रावण','बाण','सच','कड़वा','दुर्लभ','मृग','श्रीराम','सीता'],h1='मारीच ने रावण को',h2='क्यों रोका था?',h3='Ramayan ke Ankahe Patra #14',scenes=[
 dict(k='face',who='bhm',sky='night',land='forest',y=1300,emo=dict(wide=0.5)),
 dict(k='two',who=['rav10','bhm'],sky='ember',land='forest',title='रावण पहुँचा',ts=110),
 dict(k='face',who='ram',sky='dawn',land='forest',y=1300,title='बाण का बल',ts=110,shake=1.0,fl=1.2),
 dict(k='face',who='bhm',sky='dusk',land='forest',y=1300,title='मारीच की सलाह',ts=100,emo=dict(smile=0.2)),
 dict(k='cards',sky='purple',land='forest',items=[['मीठे बोल','बहुत मिलेंगे'],['कड़वा सच','दुर्लभ है']],cy=800,title='मारीच ने कहा'),
 dict(k='two',who=['rav10','bhm'],sky='gold',rays=1100,land='forest',title='सोने का मृग',ts=110,shake=0.9,fl=1.1,emo=[dict(brow=0.4),dict(tear=1,smile=0)]),
 F('जय श्रीराम','कमेंट में लिखें',land='forest')]),
'kum14_kushavart':dict(hot=['कुशावर्त','दत्तात्रेय','तपस्या','कुशा','कमंडल','भँवर','श्राद्ध','तर्पण','गंगा','कुंभ','हरिद्वार'],h1='हरिद्वार का ये घाट',h2='कुशावर्त क्यों कहलाया?',h3='Kumbh Series #14',scenes=[
 dict(k='big',sky='dawn',land='ghat',title='कुशावर्त घाट',ts=125,ty=700),
 dict(k='face',who='sadhu',sky='gold',land='river',rays=1000,y=1300,title='ऋषि दत्तात्रेय',ts=105),
 dict(k='face',who='sadhu',sky='sea',land='river',y=1300,title='तेज़ धारा',ts=115,shake=0.6,fl=0.9,emo=dict(wide=0.6,smile=0)),
 dict(k='pond',sky='dusk',n=0,title='भँवर में घूमा सामान',ts=90),
 dict(k='cards',sky='purple',land='river',items=[['कुश','पवित्र घास'],['आवर्त','भँवर']],cy=800,title='कुशावर्त'),
 dict(k='crowd',who=['brh','devi','sadhu','urm'],gap=230,r=100,sky='dawn',land='ghat',title='श्राद्ध और तर्पण',ts=100),
 F('हर हर गंगे','कमेंट में लिखें',land='ghat')]),
'jyo14_somnath':dict(hot=['सोमनाथ','मंदिर','आस्था','पटेल','संकल्प','राजेंद्र','प्रतिष्ठा','1947','1951'],h1='टूटा सोमनाथ मंदिर',h2='फिर किसने बनवाया?',h3='Jyotirling Yatra #14',scenes=[
 dict(k='big',sky='dusk',land='temple',title='सोमनाथ',ts=160,ty=800),
 dict(k='big',sky='ember',land='temple',title='कई बार हमले',ts=110,shake=0.7,fl=0.9),
 dict(k='lingam',sky='night',rays=1200,title='अटूट आस्था',ts=115),
 dict(k='cards',sky='dawn',land='temple',items=[['1947','सरदार पटेल का संकल्प']],cy=760),
 dict(k='crowd',who=['brh','devi','sadhu','urm','boy'],gap=200,r=95,sky='day',land='temple',title='जन सहयोग',ts=115),
 dict(k='cards',sky='gold',rays=1100,land='temple',items=[['1951','प्राण प्रतिष्ठा']],cy=760,title='भव्य सोमनाथ',shake=0.4,fl=0.6),
 F('जय सोमनाथ','कमेंट में लिखें',land='temple')]),
}
