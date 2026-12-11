from specs1 import F
SPECS={
'ank21_lankini':dict(hot=['हनुमान','लंका','लंकिनी','थप्पड़','घूँसा','ब्रह्मा','वानर','राक्षसों','अंत'],h1='हनुमान को लंका में',h2='किसने रोका?',h3='Ramayan ke Ankahe Patra #21',scenes=[
 dict(k='gate',who='han',sky='night',y=1330,emo=dict(smile=0.2)),
 dict(k='gate',who='lank',sky='purple',y=1320,r=200,title='लंकिनी',ts=140,sub='लंका की रक्षक',sy=520,ss=80,emo=dict(brow=0.3,smile=0)),
 dict(k='two',who=['lank','han'],sky='ember',land='temple',y=1250,title='कौन हो तुम?',ts=120,shake=1.6,emo=[dict(brow=0.35,smile=0),dict(smile=0.1)]),
 dict(k='body',who='han',sky='dusk',land='temple',a1=1.5,a2=0.1,s=1.55,title='बाएँ हाथ का घूँसा',ts=100,shake=1.8,fl=1.8,emo=dict(smile=0.2)),
 dict(k='face',who='lank',sky='purple',land='mount',y=1300,title='ब्रह्मा की बात',ts=115,sub='सच हो गई!',sy=500,ss=80,emo=dict(wide=0.6,brow=0.05,smile=0)),
 dict(k='cards',sky='ember',land='temple',items=[['वानर जीता','यही है संकेत'],['राक्षसों का','अंत निकट']],cy=700),
 F('जय हनुमान','कमेंट में लिखें')]),
'kum21_jahnavi':dict(hot=['ऋषि','गंगा','भगीरथ','जह्नु','यज्ञ','पी','बेटी','कानों','जाह्नवी','कुंभ'],h1='एक ऋषि ने पूरी',h2='गंगा पी ली!',h3='Kumbh Series #21',scenes=[
 dict(k='jahnu',mode='in',sky='sea',emo=dict(brow=0.2,smile=0)),
 dict(k='two',who=['bhimp','devi'],sky='dawn',land='river',y=1190,title='भगीरथ का तप',ts=110,emo=[dict(smile=0.3),dict(smile=0.5)]),
 dict(k='yagya',who='sadhu',sky='dusk',land='forest',title='जह्नु का यज्ञ',ts=110,y=800,shake=2.0,emo=dict(brow=0.1,smile=0.1)),
 dict(k='jahnu',mode='in',sky='ember',title='सारा जल पी लिया',ts=105,shake=0.8,fl=0.8,emo=dict(brow=0.35,smile=0)),
 dict(k='crowd',who=['ind','brh','sadhu'],sky='purple',land='forest',y=1250,gap=320,title='देवताओं की विनती',ts=100),
 dict(k='jahnu',mode='out',sky='gold',title='जाह्नवी',ts=150,sub='जह्नु की बेटी',sy=520,ss=80,emo=dict(smile=0.5)),
 F('हर हर गंगे','कुंभ 2027 हरिद्वार',land='ghat')]),
'jyo21_stotra':dict(hot=['12','ज्योतिर्लिंग','सोमनाथ','महाकाल','रामेश्वर','विश्वनाथ','केदारनाथ','सात','महादेव','श्लोक'],h1='1 श्लोक में 12',h2='ज्योतिर्लिंग!',h3='Jyotirling Yatra #21',scenes=[
 dict(k='lingam',sky='purple'),
 dict(k='om',sky='night',land='river',title='सौराष्ट्रे सोमनाथं च',ts=90,sub='द्वादश ज्योतिर्लिंग स्तोत्र',sy=480,ss=62),
 dict(k='cards',sky='dusk',items=[['1. सोमनाथ','गुजरात'],['2. मल्लिकार्जुन','आंध्र प्रदेश'],['3. महाकाल','उज्जैन'],['4. ओंकारेश्वर','मध्य प्रदेश']],cy=620,isz=88,step=0.17),
 dict(k='cards',sky='sea',items=[['5. वैद्यनाथ','वैद्यनाथ धाम'],['6. भीमाशंकर','महाराष्ट्र'],['7. रामेश्वर','तमिलनाडु'],['8. नागेश्वर','दारुकावन']],cy=620,isz=88,step=0.17),
 dict(k='cards',sky='purple',items=[['9. विश्वनाथ','काशी'],['10. त्र्यंबक','नासिक'],['11. केदारनाथ','उत्तराखंड'],['12. घृष्णेश्वर','महाराष्ट्र']],cy=620,isz=88,step=0.17),
 dict(k='lingam',sky='gold',title='सुबह और शाम',ts=115,sub='नाम स्मरण',sy=520,shake=0.6,fl=0.8),
 F('हर हर महादेव','कितने दर्शन किए?')]),
}
