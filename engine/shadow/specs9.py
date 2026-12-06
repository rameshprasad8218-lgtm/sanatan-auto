from specs1 import F
SPECS={
'ank16_sulochana':dict(hot=['मेघनाद','सुलोचना','श्रीराम','लक्ष्मण','पतिव्रता','शीश','सम्मान','मर्यादा'],h1='मेघनाद की पत्नी',h2='राम के पास क्यों गई?',h3='Ramayan ke Ankahe Patra #16',scenes=[
 dict(k='two',who=['sul','ram'],sky='purple',land='forest',emo=[dict(smile=0),dict(smile=0)]),
 dict(k='two',who=['lak','megh'],sky='ember',title='लक्ष्मण - मेघनाद',ts=95,shake=0.6,fl=0.9),
 dict(k='face',who='sul',sky='dusk',land='temple',y=1300,title='सुलोचना',sub='नागराज की पुत्री',sy=480,emo=dict(smile=0.2)),
 dict(k='body',who='sul',sky='night',land='forest',title='निडर कदम',ts=110,walk=1),
 dict(k='two',who=['ram','sul'],sky='gold',rays=1100,title='पूरा सम्मान',ts=110,shake=0.4,fl=0.6,emo=[dict(smile=0.35),dict(smile=0.15)]),
 dict(k='big',sky='gold',rays=1100,land='temple',title='यही मर्यादा है',ts=115,petals=1),
 F('जय श्रीराम','कमेंट में लिखें',land='temple')]),
'kum16_chandi':dict(hot=['चंडी','शुंभ','निशुंभ','पार्वती','चंड','मुंड','नील','पर्वत','कुंभ'],h1='माँ चंडी पहाड़ की',h2='चोटी पर क्यों?',h3='Kumbh Series #16',scenes=[
 dict(k='hill',sky='dusk'),
 dict(k='cards',sky='ember',land='mount',items=[['शुंभ - निशुंभ','स्वर्ग पर कब्ज़ा']],cy=800),
 dict(k='face',who='devi',sky='gold',rays=1100,y=1300,title='माँ चंडी प्रकट',ts=105,shake=0.4,fl=0.6),
 dict(k='trish',sky='ember',land='mount',title='असुरों का अंत',ts=110,shake=0.8,fl=1.1),
 dict(k='face',who='devi',sky='night',land='mount',y=1300,title='नील पर्वत',emo=dict(blink=1,smile=0.5)),
 dict(k='hill',sky='gold',rays=760,title='चंडी देवी मंदिर',ts=105,petals=1),
 F('जय माँ चंडी','कमेंट में लिखें',land='mount')]),
'jyo16_bhimshila':dict(hot=['केदारनाथ','मंदिर','बाढ़','सैलाब','चट्टान','धारा','भीम','शिला','2013'],h1='2013 की बाढ़ में',h2='केदारनाथ कैसे बचा?',h3='Jyotirling Yatra #16',scenes=[
 dict(k='bhim',sky='snow',land='snow',flood=1),
 dict(k='bhim',sky='night',land='snow',flood=1,title='जून 2013',shake=0.5,fl=0.8),
 dict(k='bhim',sky='ember',land='snow',flood=1,title='भारी तबाही',ts=110,shake=1.2),
 dict(k='bhim',sky='dusk',land='snow',flood=1,rock='drop',title='विशाल चट्टान',ts=110,shake=1.4,fl=1.5),
 dict(k='bhim',sky='sea',land='snow',flood=1,rock=1,title='धारा दो हिस्सों में',ts=95),
 dict(k='bhim',sky='gold',rays=900,land='snow',rock=1,title='भीम शिला',ts=120,petals=1),
 F('हर हर महादेव','कमेंट में लिखें',land='snow')]),
}
