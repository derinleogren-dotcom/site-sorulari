# E8.2.L1 · 2. aşama
from kart8 import *
from faz2 import sec

T = {
 1: dict(kok="Emre asks Elif: \"What do you usually do after school?\" The picture shows Elif in her room after school.\n\n**Which of the following completes Elif's answer in the speech bubble?**"),
 2: dict(kok="For the school magazine, four teenagers talk about their hobbies. The pictures I–IV show them in their free time.\na) I'm keen on art. I paint every weekend.\nb) I can't stand sitting still. I love ball games.\nc) I'm fond of reading novels.\nd) Music is my passion. I practise every day.\n\n**Which matching of the pictures and the sentences is correct?**"),
 3: dict(kok="Can keeps a planner for his after-school activities. This is his plan for a usual week.\n\n**Which of the following is correct according to Can's planner?**",
         g=lambda GD, n: tablo(GD, n, "Can's usual week", ["Day", "After school"], [["Monday", "football practice"], ["Tuesday", "guitar lesson"], ["Wednesday", "football practice"], ["Thursday", "reading club"], ["Friday", "football practice"], ["Saturday", "cycling with Dad"], ["Sunday", "—"]], ilk_gen=0.32, renk="mor"),
         cizim="Can'ın haftalık planı (metin): 3 futbol, 1 gitar, 1 okuma kulübü, cumartesi bisiklet.", uyaran="tablo"),
 4: dict(kok="A school asked its 8th-grade students: \"What do you do every day in your free time?\" Each student chose one activity, and the results are in the graph.\nI. Fewer students read every day than ride a bike.\nII. Twice as many students use the computer as ride a bike.\nIII. Watching TV is the most popular activity.\n\n**Which of the statements are correct according to the graph?**",
         g=lambda GD, n: cubuk(GD, n, "What do you do every day in your free time?", ["watching TV", "using the computer", "reading", "cycling"], [12, 18, 6, 9], 20, 2, ikonlar=["i:televizyon", "i:bilgisayar", "i:kitap_acik", "i:bisiklet"]),
         cizim="Başlıklı sütun grafiği, yazılı kategoriler: TV 12, computer 18, reading 6, cycling 9.", uyaran="grafik"),
 5: dict(kok="On Monday morning, Defne and Can are chatting about their weekends.\n\n**According to the chat, how often does Can go to the cinema?**"),
 6: dict(kok="It is Saturday morning at Emre's house. His mother comes into his room.\n\n**Which of the following is correct according to the picture?**"),
 7: dict(kok="Early in the morning, Elif sees Defne in the park.\n<i>Elif:</i> Do you go jogging every morning, Defne?\n\n**According to the picture, which is the best answer for Defne?**"),
 8: dict(kok="Can wrote a short post about himself on the class blog.\n\n**Which sentence in Can's post does <u>NOT</u> match the others?**",
         g=lambda GD, n: sosyal(GD, n, "Can · 8/A class blog", "can", "(I) I'm a real couch potato. (II) I spend hours watching TV on the sofa. (III) I go to the gym every day after school. (IV) I don't like doing exercise.", gorsel_ikonlar=("televizyon", "cips_paket"), begeni="12 likes", yorumlar=[("Emre", "Same here! Movie night on Friday?")], zaman="Monday, 7 p.m."),
         cizim="Can'ın sınıf blogu gönderisi: (I)–(IV) cümleleri, TV ve cips fotoğrafı.", uyaran="belge"),
 9: dict(kok="Pictures I, II and III show Elif's usual weekday from morning to evening.\na) She practises the piano in the evening.\nb) She goes jogging early in the morning.\nc) She has lessons at school during the day.\n\n**Which order of the sentences matches pictures I, II and III?**"),
 10: dict(kok="The table shows what three teenagers like (✓) and don't like (✗). One of them says: \"I'm keen on music and reading, but I'm not interested in football at all.\"\n\n**According to the table, who is speaking?**",
          g=lambda GD, n: tablo(GD, n, "What do they like?", ["", "music", "football", "computer games", "reading"], [["Can", "OK", "OK", "X", "OK"], ["Elif", "OK", "X", "OK", "OK"], ["Emre", "X", "OK", "OK", "X"]], avatarlar=["can", "elif", "emre"], renk="sari", boy=34),
          cizim="Can, Elif, Emre × müzik, futbol, bilgisayar oyunu, okuma tik/çarpı tablosu (adlı).", uyaran="tablo"),
 11: dict(kok="Defne is at the supermarket with her mum, and she is texting her friend Zeynep.\n\n**How does Defne feel about shopping with her mum, according to her messages?**",
          g=lambda GD, n: telefon(GD, n, "Zeynep", [("sag", "I'm at the supermarket with Mum AGAIN. It's the third time this week!", "17:20"), ("sol", "Haha, poor you! Are you having fun?", "17:21"), ("sag", "Oh no, not at all. This is so boring! I'd rather be at home with my books.", "17:22")], avatar_ad="zeynep", saat="17:22", W=1100, gen=0.8),
          cizim="Defne'nin Zeynep'le mesajlaşması: süpermarkette sıkılıyor.", uyaran="belge"),
 12: dict(kok="Zeynep talks about her free time in a school video: \"I'm crazy about technology. I spend most of my free time designing websites and chatting with my online friends.\"\n\n**Which of the pictures A–D shows Zeynep's favourite free-time activity?**"),
 13: dict(kok="On Friday evening, Emre and Elif are chatting about films.\n\n**What does Elif prefer, according to the chat?**"),
 14: dict(kok="Emre's phone shows him a weekly screen-time report. Emre says: \"I spend too much time on my phone. I check it every five minutes, even at school.\"\n\n**Which of the following is <u>NOT</u> true about Emre, according to the report and his words?**",
          g=lambda GD, n: ekran(GD, n, "Screen Time · This Week", [("Daily average", "5 hours 20 minutes"), ("Phone checks", "about 12 times an hour"), ("At school (8:30–15:30)", "42 checks a day"), ("Most used app", "Chat (3 hours a day)")], tur="kiosk", ikon_ad="akilli_telefon", renk="#8A6BB8"),
          cizim="Telefon ekran süresi raporu: günlük 5 sa 20 dk, saatte ~12 kontrol, okulda 42 kontrol.", uyaran="belge"),
 15: dict(kok="Kerem introduces himself on a radio programme for teenagers:\n\"Hi, I'm Kerem. I'm fourteen. I go to the swimming pool three times a week. On Sundays, I usually visit my grandparents. I never miss my favourite TV show on Friday nights.\"\n\n**What does Kerem do on Friday nights?**"),
 16: dict(kok="Ece is talking about her sister in a video call:\n\"My sister is a bookworm. She reads at least two books every week.\"\n\n**What does 'bookworm' mean in Ece's sentence?**"),
 17: dict(kok="Ali and Ece are doing a free-time survey in the English lesson.\n<i>Ali:</i> How often do you play computer games?\n<i>Ece:</i> ______\n\n**Which is the best answer for Ece?**"),
 18: dict(kok="A teenager talks about sports in a podcast:\n\"I like playing basketball, but I prefer swimming because it's more relaxing. I hate getting up early, so I always go to the pool in the afternoon.\"\n\n**Which of the following is correct about the speaker?**"),
 19: dict(kok="Zeynep's mother tells a friend about her daughter's week:\n\"Zeynep is a busy teenager. She has violin lessons on Mondays and Wednesdays, and she goes to drama club on Tuesdays. On Thursdays, she helps her grandmother with shopping. She keeps Fridays free for her friends.\"\n\n**On which day can Zeynep go to the cinema with her friends?**"),
 20: dict(kok="A fourteen-year-old talks about how his life has changed:\n\"When I was younger, I watched cartoons every afternoon. Now I'm fourteen, and I prefer spending my free time outside. I play tennis twice a week and go hiking with my dad once a month.\"\n\n**What can we understand from the speaker's words?**"),
}

O = {
 1: dict(kok="Elif and Ali are chatting about their weekends."),
 2: dict(kok="Defne shows her weekly plan to her classmates. Each icon is one activity."),
 3: dict(kok="Three teenagers talk about reading in a class discussion.\nKerem: \"I can't stand reading. I prefer playing basketball.\"\nZeynep: \"I'm fond of reading. I read every night before bed.\"\nYusuf: \"I don't mind reading, but I enjoy chess more.\""),
 4: dict(kok="Mert kept a diary of his free time for one week. The graph shows how many hours he spent on four activities.",
         g=lambda GD, n: cubuk(GD, n, "Mert's free time in one week", ["watching TV", "using the computer", "reading", "cycling"], [8, 14, 3, 5], 16, 2, y_adi="Hours", renk="yesil"),
         cizim="Başlıklı sütun grafiği (saat): TV 8, computer 14, reading 3, cycling 5.", uyaran="grafik"),
 5: dict(kok="Selin talks about her week on the school radio:\n\"On weekdays, I get up at 6:30 and go to school by bus. After school, I usually have a snack and do my homework. I go to my dance class on Tuesdays and Thursdays. On weekends, I sometimes go shopping with my friends, but I never go to bed early!\""),
}
