from specs1 import F
SPECS={
'ank11_tara':dict(hot=['तारा','चेतावनी','सुग्रीव','श्रीराम','लक्ष्मण','अंगद','युवराज','बाली','युद्ध','आख़िरी'],h1='तारा ने बाली को',h2='क्या चेतावनी दी?',h3='Ramayan ke Ankahe Patra #11',scenes=[
 dict(k='two',who=['tara','bali'],sky='dusk',emo=[dict(tear=1,smile=0),dict(brow=0.28)]),
 dict(k='face',who='sugr',sky='ember',land='forest',y=1280,title='फिर वही ललकार!',ts=105,shake=0.5),
 dict(k='face',who='tara',sky='night',moon=[860,560,80],y=1300,title='ज़रूर कोई साथ है',ts=100),
 dict(k='two',who=['ram','lak2'],sky='dawn',land='forest',rays=900,title='अयोध्या के राजकुमार',ts=95,emo=[dict(smile=0.3),dict(smile=0.2)]),
 dict(k='cards',sky='purple',items=[['संधि','सुग्रीव से बैर छोड़िए'],['युवराज','भाई को सम्मान दीजिए']],cy=800,title='तारा की सलाह'),
 dict(k='body',who='bali',walk=1,sky='ember',land='forest',title='बाली नहीं माना',ts=110,fl=0.5,shake=1.2),
 F('जय श्रीराम','कमेंट में लिखें',land='forest')]),
'kum11_bhimgoda':dict(hot=['भीम','घुटने','घुटना','कुंड','पांडव','प्यास','पानी','जल','भीमगोड़ा','हिमालय'],h1='भीम के घुटने से',h2='कुंड कैसे बना?',h3='Kumbh Series #11',scenes=[
 dict(k='kund',who='bhimp',hit=1,sky='dusk',shake=0.8,emo=dict(brow=0.25)),
 dict(k='body',who='bhimp',walk=1,sky='snow',land='snow',title='हिमालय की ओर',ts=105),
 dict(k='two',who=['bhimp','devi'],sky='ember',sun=[540,640,150],title='बहुत प्यास लगी',ts=105,emo=[dict(smile=0),dict(tear=1,smile=0)]),
 dict(k='cards',sky='ember',land='ground',items=[['पानी?','दूर-दूर तक नहीं']],cy=860,isz=130,title='अब क्या करें?'),
 dict(k='body',who='bhimp',sky='purple',land='ground',s=1.45,title='महाबली का प्रहार',ts=100,shake=1.2,fl=1.2),
 dict(k='kund',hit=1,sky='gold',rays=1100,title='भीमगोड़ा कुंड',ts=110),
 F('हर हर गंगे','कमेंट में लिखें',land='ghat')]),
'jyo11_grishna':dict(hot=['सौतन','बेटा','बेटे','घुश्मा','शिव','शिवलिंग','सुदेहा','तालाब','पूजा','जीवित','घृष्णेश्वर','महादेव'],h1='बेटा छिना, फिर भी',h2='पूजा क्यों न छोड़ी?',h3='Jyotirling Yatra #11',scenes=[
 dict(k='face',who='ghu',sky='night',y=1300,emo=dict(tear=1,smile=0)),
 dict(k='face',who='ghu',sky='dawn',land='river',y=1270,title='घुश्मा की भक्ति',ts=105,emo=dict(blink=1,smile=0.4)),
 dict(k='pond',sky='gold',title='रोज़ 101 शिवलिंग',ts=100),
 dict(k='two',who=['sude','boy'],sky='purple',title='ईर्ष्या की आग',ts=105,emo=[dict(brow=0.3),dict(smile=0.7)]),
 dict(k='pond',n=0,sky='night',moon=[840,560,80],title='काली रात',ts=110,shake=0.4),
 dict(k='two',who=['ghu','boy'],sky='gold',rays=1100,fl=1.4,title='बेटा लौट आया!',ts=105,emo=[dict(tear=1,smile=0.7),dict(smile=0.8)]),
 F('घृष्णेश्वर','हर हर महादेव',k='lingam',land='river')]),
}
