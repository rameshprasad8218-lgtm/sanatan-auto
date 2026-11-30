from specs1 import F
SPECS={
'ank10_sumitra':dict(hot=['सुमित्रा','लक्ष्मण','राम','वनवास','सीता','दशरथ','अयोध्या','माँ','श्रीराम'],h1='वनवास से पहले माँ',h2='सुमित्रा ने क्या कहा?',h3='Ramayan ke Ankahe Patra #10',scenes=[
 dict(k='two',who=['sum','lak2'],sky='dusk',emo=[dict(tear=1,smile=0.15),dict(smile=0.1)]),
 dict(k='body',who='ram',walk=1,sky='ember',land='temple',title='चौदह साल वनवास',ts=100),
 dict(k='face',who='lak2',sky='dawn',land='forest',y=1280,title='मैं भी जाऊँगा',ts=105,emo=dict(brow=0.1)),
 dict(k='face',who='sum',sky='gold',rays=1100,y=1250,title='माँ सुमित्रा',emo=dict(smile=0.4)),
 dict(k='cards',sky='purple',items=[['राम','पिता दशरथ समान'],['सीता','माँ समान']],cy=800,isz=110,title='माँ की सीख'),
 dict(k='cards',sky='night',land='forest',items=[['वन','यही अयोध्या']],cy=800,isz=130,title='सुख से जाओ',sub='वाल्मीकि रामायण, अयोध्याकांड',sy=520,ss=58,fl=0.4),
 F('जय श्रीराम','कमेंट में लिखें',land='river')]),
'kum10_daksh':dict(hot=['दक्ष','बकरे','कनखल','महायज्ञ','महादेव','सती','वीरभद्र','शिव','कुंभ'],h1='दक्ष को बकरे का',h2='सिर क्यों लगा?',h3='Kumbh Series #10',scenes=[
 dict(k='goat',sky='ember'),
 dict(k='yagya',who='dak',sky='dusk',title='कनखल में महायज्ञ',ts=100),
 dict(k='two',who=['dak','shv'],sky='purple',y=1180,emo=[dict(brow=0.28),dict(smile=0.15)],title='शिव को न्योता नहीं',ts=95),
 dict(k='yagya',who='devi',sky='night',emo=dict(tear=1,smile=0,blink=1),title='सती का देह त्याग',ts=100),
 dict(k='trish',sky='ember',shake=0.6,fl=0.6,title='वीरभद्र का क्रोध',ts=100),
 dict(k='goat',sky='gold',rays=1000,fl=0.4,title='महादेव की करुणा',ts=100),
 F('दक्षेश्वर महादेव','हर हर महादेव',k='lingam',land='river',ts=100)]),
'jyo10_ramesh':dict(hot=['हनुमान','रेत','शिवलिंग','श्रीराम','कैलाश','सीता','राम','महादेव','पूजा'],h1='हनुमान से रेत का',h2='शिवलिंग क्यों न हिला?',h3='Jyotirling Yatra #10',scenes=[
 dict(k='tail',sky='dusk',land='river'),
 dict(k='face',who='ram',sky='dawn',land='river',y=1250,title='श्रीराम का संकल्प',ts=100,emo=dict(blink=1,smile=0.3)),
 dict(k='body',who='han',walk=1,sky='snow',land='snow',title='कैलाश की ओर',ts=105),
 dict(k='sand',who='sita',sky='gold',title='रेत का शिवलिंग',ts=105),
 dict(k='tail',sky='ember',land='river',shake=1.4,title='पूरा ज़ोर!'),
 dict(k='two',who=['ram','han'],sky='purple',rays=900,emo=[dict(smile=0.6),dict(tear=1,smile=0.3)],title='राम ने समझाया',ts=105),
 F('रामेश्वरम','हर हर महादेव',k='twoling',sky='gold',rays=0,sun=None,sy=520,ty=330)]),
}
