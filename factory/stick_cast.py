# id, ml, en, g, age, job, skin, hair, outfit, colour, extras, role
S=["#c98d63","#d9a07a","#b8784f","#e2b08b","#c48a64","#a8714c","#e6b896","#b97c56","#d6a079","#9c6644"]
RAW = """
rajeev|രാജീവ്|Rajeev|M|42|textile shop owner|receding|shirt_mundu|#2f6db5|mustache|worried owner
anitha|അനിത|Anitha|F|38|chartered accountant|bun|saree|#8e2c5f|glasses,bindi|expert
faisal|ഫൈസൽ|Faisal|M|29|café owner|quiff|tshirt|#e0663a|beard|young founder
meera|മീര|Meera|F|26|home baker|ponytail|apron|#f3a6b8||beginner
thomas|തോമസ്|Thomas|M|58|retired bank manager|bald|kurta|#d9c89a|mustache,glasses|wise elder
shahana|ഷഹാന|Shahana|F|31|boutique owner|hijab|kurta_f|#2a9d8f||smart seller
vishnu|വിഷ്ണു|Vishnu|M|24|app founder|messy|hoodie|#5b5f97||curious youngster
latha|ലത|Latha|F|52|grocery shop owner|bun|nighty|#e9c46a|bindi|practical aunty
arjun|അർജുൻ|Arjun|M|35|govt office clerk|wavy|shirt_tuck|#f1f1f1|glasses|officer
nisha|നിഷ|Nisha|F|33|lawyer|bob|blazer|#22223b||expert
babu|ബാബു|Babu|M|47|returned Gulf NRI|short|shirt|#4caf50|mustache|worried owner
riya|റിയ|Riya|F|23|Instagram seller|long|crop|#ff7f50||beginner
joseph|ജോസഫ്|Joseph|M|61|rubber farmer|bald|lungi|#8d6e63|mustache|wise elder
sainaba|സൈനബ|Sainaba|F|45|tiffin service owner|hijab|apron|#6a4c93||practical aunty
kiran|കിരൺ|Kiran|M|27|delivery partner|cap|tshirt|#ef476f||hustler
divya|ദിവ്യ|Divya|F|29|bank officer|bob|blazer|#1d3557|glasses|officer
unni|ഉണ്ണി|Unni|M|19|college student|curly|tshirt|#06d6a0||curious youngster
sreeja|ശ്രീജ|Sreeja|F|40|Kudumbashree unit head|bun|kasavu|#f4a261|bindi|leader
rasheed|റഷീദ്|Rasheed|M|50|hardware shop owner|short|shirt|#264653|beard|worried owner
ammini|അമ്മിണി|Ammini|F|68|pickle maker grandma|bun|saree|#e5e5e5|glasses|wise elder
sajan|സജൻ|Sajan|M|38|auto driver turned taxi app owner|wavy|shirt|#ffb703|mustache|hustler
fathima|ഫാത്തിമ|Fathima|F|25|fashion designer|hijab|kurta_f|#ff006e||young founder
gopi|ഗോപി|Gopi|M|55|tea shop owner|bald|lungi|#f1faee|mustache|practical uncle
ancy|ആൻസി|Ancy|F|34|nurse turned clinic owner|ponytail|nurse|#90e0ef||smart seller
hari|ഹരി|Hari|M|44|tax consultant|receding|shirt_tuck|#a8dadc|glasses,mustache|expert
neethu|നീതു|Neethu|F|28|YouTuber|long|hoodie|#c77dff||influencer
ashraf|അഷ്റഫ്|Ashraf|M|36|mobile shop owner|quiff|shirt|#3a86ff|beard|hustler
susheela|സുശീല|Susheela|F|57|ration shop owner|bun|saree|#2b9348|bindi|practical aunty
manu|മനു|Manu|M|31|software engineer quitting job|messy|hoodie|#343a40|glasses|dreamer
jaseena|ജസീന|Jaseena|F|30|cake studio owner|hijab|apron|#ffafcc||beginner
vargheese|വർഗീസ്|Vargheese|M|64|old textile tycoon|bald|kurta|#ffffff|glasses|rich uncle
akhil|അഖിൽ|Akhil|M|26|wedding photographer|curly|tshirt|#111111|beard|hustler
lekha|ലേഖ|Lekha|F|43|school teacher side business|plait|saree|#b5179e|glasses,bindi|beginner
shibu|ഷിബു|Shibu|M|39|fish exporter|short|shirt_mundu|#0077b6|mustache|worried owner
gayathri|ഗായത്രി|Gayathri|F|27|ayurveda spa owner|long|kurta_f|#80b918|bindi|young founder
noufal|നൗഫൽ|Noufal|M|33|restaurant chain owner|quiff|blazer|#6d597a|beard|rich uncle
bindhu|ബിന്ദു|Bindhu|F|48|panchayat member|bun|kasavu|#e63946|bindi|officer
siddharth|സിദ്ധാർത്ഥ്|Siddharth|M|30|investor|wavy|blazer|#14213d|glasses|investor
anu|അനു|Anu|F|22|MBA intern|ponytail|tshirt|#ffd166||curious youngster
mathew|മാത്യു|Mathew|M|52|bank loan manager|receding|shirt_tuck|#caf0f8|glasses,mustache|officer
"""
CAST=[]
for i,l in enumerate(x for x in RAW.strip().split("\n")):
    p=l.split("|"); CAST.append((p[0],p[1],p[2],p[3],int(p[4]),p[5],S[i%len(S)],p[6],p[7],p[8],[e for e in p[9].split(",") if e],p[10]))
MORE = """
appu|അപ്പു|Appu|M|10|school boy, helps dad|messy|school|#ffffff||kid
chinnu|ചിന്നു|Chinnu|F|12|school girl, sells drawings|plait|school|#ffffff||kid
aadhi|ആദി|Aadhi|M|16|teen gamer, sells online|spiky|hoodie|#ff006e||teen
zara|സാറ|Zara|F|15|teen, teaches mom Instagram|ponytail|tshirt|#8338ec||teen
kuttan|കുട്ടൻ|Kuttan|M|8|little brother|curly|tshirt|#ffbe0b||kid
molu|മോളു|Molu|F|7|little sister|bob|kurta_f|#ff99c8||kid
appooppan|അപ്പൂപ്പൻ|Appooppan|M|78|grandfather, old trader|bald|lungi|#ffffff|glasses,mustache|grandparent
ammoomma|അമ്മൂമ്മ|Ammoomma|F|75|grandmother|bun|kasavu|#f8f3e3|glasses|grandparent
uppuppa|ഉപ്പൂപ്പ|Uppuppa|M|80|grandfather|bald|jubba|#ffffff|beard|grandparent
valyammachi|വല്യമ്മച്ചി|Valyammachi|F|77|grandmother|bun|kurta_f|#ffffff|glasses|grandparent
shajahan|ഷാജഹാൻ|Shajahan|M|42|police officer turned security agency|short|uniform|#b5a36b|mustache|officer
lincy|ലിൻസി|Lincy|F|29|staff nurse planning clinic|ponytail|nurse|#ffffff||beginner
prakash|പ്രകാശ്|Prakash|M|46|bakery chain owner|receding|apron|#ffe8d6|mustache|rich uncle
salma|സൽമ|Salma|F|36|home tailoring unit|hijab|kurta_f|#bc4749||practical aunty
rahul|രാഹുൽ|Rahul|M|28|gym owner|spiky|tshirt|#d00000||hustler
sneha|സ്നേഹ|Sneha|F|24|content creator|ponytail|crop|#4cc9f0||influencer
kunjumon|കുഞ്ഞുമോൻ|Kunjumon|M|66|coconut trader|bald|lungi|#bfd200|mustache|wise elder
reshma|രേഷ്മ|Reshma|F|32|GST practitioner|bun|blazer|#3d405b|glasses|expert
anoop|അനൂപ്|Anoop|M|34|event manager|wavy|shirt|#f72585||hustler
mini|മിനി|Mini|F|46|beauty parlour owner|long|saree|#ff8fab|bindi|smart seller
shameer|ഷമീർ|Shameer|M|41|spices exporter|short|kurta|#99582a|beard|worried owner
pooja|പൂജ|Pooja|F|21|engineering student|plait|hoodie|#7209b7||curious youngster
dev|ദേവ്|Dev|M|23|startup intern|spiky|tshirt|#4361ee||curious youngster
sudha|സുധ|Sudha|F|60|retired teacher|bun|kasavu|#588157|glasses|wise elder
jithin|ജിതിൻ|Jithin|M|32|electrician contractor|cap|shirt|#ff9f1c|mustache|hustler
haritha|ഹരിത|Haritha|F|35|organic farm owner|plait|kurta_f|#6a994e|bindi|young founder
ali|അലി|Ali|M|58|Gulf returnee restaurant|bald|jubba|#e9edc9|beard|rich uncle
ammu|അമ്മു|Ammu|F|26|graphic designer|curly|hoodie|#ff595e||dreamer
saji|സജി|Saji|M|45|chit fund agent|wavy|shirt_tuck|#ced4da|mustache|officer
deepa|ദീപ|Deepa|F|39|insurance agent|bob|blazer|#9d0208|bindi|smart seller
abhijith|അഭിജിത്ത്|Abhijith|M|29|food truck owner|quiff|apron|#ffba08|beard|young founder
nimmi|നിമ്മി|Nimmi|F|30|daycare owner|ponytail|kurta_f|#ffc8dd||beginner
basheer|ബഷീർ|Basheer|M|52|bakery owner|short|lungi|#d4a373|beard|practical uncle
rincy|റിൻസി|Rincy|F|28|travel agency owner|bob|blazer|#00b4d8||young founder
sabu|സാബു|Sabu|M|49|lorry owner|short|shirt|#386641|mustache|worried owner
asha|ആശ|Asha|F|44|Asha worker turned entrepreneur|bun|saree|#06aed5|bindi|leader
tony|ടോണി|Tony|M|27|car detailing shop|spiky|tshirt|#2b2d42|beard|hustler
fida|ഫിദ|Fida|F|22|online abaya seller|hijab|kurta_f|#000000||beginner
krishnan|കൃഷ്ണൻ|Krishnan|M|70|old jeweller|bald|shirt_mundu|#fcbf49|mustache,glasses|wise elder
shalini|ശാലിനി|Shalini|F|37|bank branch manager|bun|saree|#023047|glasses,bindi|officer
nithin|നിതിൻ|Nithin|M|31|real estate broker|receding|shirt_tuck|#fb8500|mustache|hustler
mariya|മരിയ|Mariya|F|25|homestay owner|long|tshirt|#8ecae6||young founder
rajan|രാജൻ|Rajan|M|57|village officer|side|uniform|#f8f9fa|glasses,mustache|officer
sumi|സുമി|Sumi|F|41|tuition centre owner|bun|kurta_f|#a7c957|glasses|beginner
yusuf|യൂസഫ്|Yusuf|M|38|perfume shop owner|quiff|jubba|#6f2dbd|beard|smart seller
kavya|കാവ്യ|Kavya|F|27|chartered accountant article|ponytail|blazer|#b56576|glasses|curious youngster
binu|ബിനു|Binu|M|43|printing press owner|short|shirt|#7b2cbf|mustache|worried owner
jessy|ജെസ്സി|Jessy|F|50|catering service owner|bun|apron|#e5989b||practical aunty
arun|അരുൺ|Arun|M|36|CA firm partner|wavy|blazer|#212529|glasses|expert
rukhiya|റുഖിയ|Rukhiya|F|55|pickle export grandma|hijab|kurta_f|#9a031e|glasses|wise elder
vipin|വിപിൻ|Vipin|M|25|delivery app rider|cap|hoodie|#38b000||hustler
sarita|സരിത|Sarita|F|33|loan officer|long|shirt_tuck|#caf0f8|glasses|officer
"""
BUILDS={}
for i,l in enumerate(MORE.strip().split("\n")):
    p=l.split("|"); CAST.append((p[0],p[1],p[2],p[3],int(p[4]),p[5],S[(i*3)%len(S)],p[6],p[7],p[8],[e for e in p[9].split(",") if e],p[10]))
