# E8.5.L2 · 2. aşama
from kart8 import *
from faz2 import sec, govde

def konus(GD, n, bg, kisi, metin, nesneler, h=0.24):
    return sahne(GD, n, bg=bg, W=1100, H=800, kisiler=[(kisi, "on_duz", 0.2, 0.99, 0.5)], nesneler=nesneler,
                 balonlar=[(0.02, 0.02, 0.96, h, 0.22, h + 0.16, metin)])
B = "______"

T = {
 1: dict(kok="Can sits down at the family computer to check his e-mails, but there is a problem. One word is missing in his speech bubble.\n\n**Which word completes what Can says in the picture?**",
        g=lambda GD, n: konus(GD, n, "ap_salon", "can", "Can: Oh no! I can't open my e-mails. I forgot my ______ again!", [("bilgisayar", 0.55, 0.97, 0.24)], h=0.18),
        cizim="Salonda Can ve bilgisayar; balonda 'forgot my ___' boşluğu.", uyaran="resim"),
 2: dict(kok="Elif lives in İzmir, and her grandmother lives in Kars. Every Sunday they talk online:\n\"Turn on your camera, Grandma! I want to see you during our video call.\"\n\n**Which of pictures A–D shows the thing Elif wants Grandma to turn on?**"),
 3: dict(kok="On a school trip, Kerem tells his friend how he passes the time on long bus journeys:\n\"I download songs from the Internet and listen to them on the bus.\"\n\n**What does 'download' mean in Kerem's sentence?**"),
 4: dict(kok="In the evening, Ali can't watch a video for his homework, so he calls Defne for help. Their phone call is in the pictures.\n\n**What is Ali's problem in the phone call?**"),
 5: dict(kok="Class 8/D made a graph of the websites they use most, but one label is still missing (?). Emre explains it to the class:\n\"Most of us use this to find information quickly. We type a few words, and it shows us many websites.\"\n\n**Which word is the missing label on the graph?**",
        g=lambda GD, n: cubuk(GD, n, "8/D · Websites we use most", ["?", "video site", "social media", "online shop"], [16, 8, 6, 3], 18, 3, ikonlar=["i:bilgisayar", "i:kamera", "i:akilli_telefon", "i:alisveris_sepeti"], renk="mavi"),
        cizim="Başlıklı grafik: ? 16, video sitesi 8, sosyal medya 6, online mağaza 3.", uyaran="grafik"),
 6: dict(kok="For an IT vocabulary game, Mrs. Er puts four word cards on the board:\nI. log in\nII. password\nIII. virus\nIV. sandwich\n\n**Which of the words are related to computers and the Internet?**"),
 7: dict(kok="Zeynep shared photos from the school trip online, and then she sent Emre a message. The chat is on Emre's phone.\n\n**What does 'comment' mean in the chat?**",
        g=lambda GD, n: telefon(GD, n, "Zeynep", [("sol", "Did you see my new post about the school trip?", "20:05"), ("sag", "Yes! I loved the photos. I left a comment under it.", "20:07"), ("sol", "Thanks! I'll read it now.", "20:08")], avatar_ad="zeynep", gen=0.94, W=850),
        cizim="Emre'nin telefonunda Zeynep sohbeti: gönderi ve altına yorum.", uyaran="ekran"),
 8: dict(kok="During an IT lesson about computer safety, the teacher describes something without saying its name:\n\"It is a bad program. It can get into your computer through e-mails and damage your files.\"\n\n**What is the teacher talking about?**"),
 9: dict(kok="Defne is sending her science project to her teacher from a library computer. This message appears on the screen.\n\n**What is happening, according to the message on the screen?**",
        g=lambda GD, n: sahne(GD, n, bg="ap_kutuphane", W=1100, H=800, kisiler=[("defne", "on_duz", 0.15, 0.99, 0.5)], nesneler=[("bilgisayar", 0.5, 0.97, 0.22)],
                              etiketler=[(0.3, 0.05, 0.66, 0.3, "Uploading 'Science Project.pdf' … 80% complete.\nPlease don't close this page.", True)]),
        cizim="Kütüphanede Defne ve bilgisayar; büyük ekran kutusunda yükleme mesajı.", uyaran="ekran"),
 10: dict(kok="Ece wants to see her exam results on the school website, but she can't remember her password. The login page is on the screen.\n\n**What should Ece click on the login page?**",
          g=lambda GD, n: ekran(GD, n, "SCHOOL WEBSITE · Login", [("Username", "____________"), ("Password", "____________"), ("", "[ LOG IN ]"), ("", "Forgot your password?")], tur="tv", ikon_ad="bilgisayar", renk="#34507A", W=1100, H=760),
          cizim="Okul sitesi giriş ekranı: kullanıcı adı, şifre, LOG IN, 'Forgot your password?'.", uyaran="ekran"),
 11: dict(kok="Defne complains about her brother to her friend:\n\"My brother is always online. He chats with his friends all day.\"\n\n**What is the opposite of 'online'?**"),
 12: dict(kok="Three friends answered a survey about how they contact people online, and the results are in the table. Then one of them describes their habits in a school podcast:\n\"I send e-mails, but I never make video calls.\"\n\n**Who is speaking in the podcast, according to the table?**",
          g=lambda GD, n: tablo(GD, n, "How do we contact people online?", ["", "chat", "video call", "e-mail"], [["Can", "OK", "OK", "OK"], ["Elif", "OK", "OK", "X"], ["Emre", "OK", "X", "OK"]], avatarlar=["can", "elif", "emre"], renk="turuncu"),
          cizim="Adlı tablo: Can üçü de; Elif sohbet+görüntülü; Emre sohbet+e-posta (SI2 tekrarından ayrıştı).", uyaran="tablo"),
 13: dict(kok="Zeynep writes about her weekend habits in her English diary:\n\"On rainy days, I stay at home and surf the ______ for hours.\"\n\n**Which word completes Zeynep's sentence?**"),
 14: dict(kok="Kerem finished his homework at home, and he calls his teacher at school to ask how to send it. Their phone call is in the pictures.\n\n**What does 'attachment' mean in the phone call?**"),
 15: dict(kok="Ali's phone keeps a record of his online time, and he shares the chart with his class during a lesson about screen habits.\n\n**Which sentence is correct, according to the chart?**",
          g=lambda GD, n: pasta(GD, n, "How Ali spends his time online", ["watching videos", "playing games", "chatting"], [50, 30, 20]),
          cizim="Başlıklı pasta: video %50, oyun %30, sohbet %20.", uyaran="grafik"),
 16: dict(kok="Yusuf wants to play a new online game, but the website asks him some questions. He tells his sister about it.\n\n**Which of the following is 'personal information' in Yusuf's words in the picture?**",
          g=lambda GD, n: konus(GD, n, "ap_salon", "yusuf", "Yusuf: This game website asks for my home address. I don't want to share my personal information with strangers!", [("bilgisayar", 0.55, 0.97, 0.24)]),
          cizim="Salonda Yusuf ve bilgisayar; balonda ev adresi ve kişisel bilgi.", uyaran="resim"),
 17: dict(kok="A notice is read aloud by the librarian in the school library:\n\"When you finish using the library computers, please log out of your account.\"\n\n**What does 'log out' mean?**"),
 18: dict(kok="Mrs. Aksoy is shopping on a website for her daughter's birthday, and she tells her husband:\n\"I put the shoes in my online shopping cart, but I didn't pay for them yet.\"\n\n**Which of pictures A–D shows the meaning of 'shopping cart'?**"),
 19: dict(kok="At breakfast, Can's father talks about his old computer:\n\"My computer was very slow, so I installed the new update last night. Now it works much faster, and it's safer too.\"\n\n**What does 'update' mean in his words?**"),
 20: dict(kok="Elif spent Saturday at her grandma's house in the village. On Sunday, she finds many messages from Can on her phone.\n\n**Why didn't Elif answer Can's messages, according to the chat?**",
          g=lambda GD, n: telefon(GD, n, "Can", [("sol", "Elif! Why didn't you answer my messages?", "09:40"), ("sag", "Sorry! I was offline all day. There's no Wi-Fi in my grandma's village.", "09:52")], avatar_ad="can", gen=0.94, W=850),
          cizim="Elif'in telefonunda Can sohbeti: köyde Wi-Fi yok, çevrimdışıydı.", uyaran="ekran"),
}

O = {
 1: dict(kok="Emre explains his evening routine to his cousin while he sits at the computer in his room.",
         g=lambda GD, n: konus(GD, n, "ap_salon", "emre", "Emre: First I log in with my password. Then I download my homework from the school website.", [("bilgisayar", 0.55, 0.97, 0.24)], h=0.2),
         cizim="Salonda Emre ve bilgisayar; balonda log in, password, download, website.", uyaran="resim"),
 2: dict(kok="Your IT teacher gives you a vocabulary worksheet. Match the words with the definitions.\nWords: upload, attachment, offline, search engine\n1. not connected to the Internet\n2. a file you send with an e-mail\n3. to send a file from your computer to the Internet\n4. a website that helps you find information"),
 3: dict(kok="The IT teacher made a graph of the class's Internet problems at home, but two labels are missing. She explains the results:\n\"I asked you which Internet problem happens most often at home. A slow connection is the biggest problem. Forgetting passwords comes second.\"",
         g=lambda GD, n: cubuk(GD, n, "Our Internet problems at home", ["I ?", "II ?", "virus", "broken screen"], [14, 9, 5, 2], 16, 2, ikonlar=["i:bilgisayar"] * 4, renk="kirmizi"),
         cizim="Başlıklı grafik: I ? 14, II ? 9, virüs 5, kırık ekran 2.", uyaran="grafik"),
 4: dict(kok="Can and Defne are working on a class project together. Can sends Defne some messages, and her last answer is missing.",
         g=lambda GD, n: telefon(GD, n, "Can", [("sol", "Defne, were you offline yesterday?", "18:10"), ("sag", "Yes, I was at my grandma's. Why?", "18:12"), ("sol", "I shared a new post about our project. Can you leave a comment?", "18:13"), ("sag", B, "18:14")], avatar_ad="can", gen=0.94, W=850),
         cizim="Defne'nin telefonunda Can sohbeti; son satır boş.", uyaran="ekran"),
 5: dict(kok="Pictures I–III are on a poster in the computer lab. Each one is about an Internet word: video call, online shopping, e-book."),
}
