from bas import ust, resim
TEMA, KOD, AD = "ingilizce", "E8.1.SI1_E1", "How to Say a Kind “No”"
MSJ = [("Kaan", "Sure, that sounds great! I’ll bring some sandwiches."), ("Elif", "I’d love to, but I can’t. I have a swimming race on Saturday. How about Sunday?"),
       ("Deniz", "Awesome! What time does it finish?"), ("Can", "Sorry, I can’t make it. My cousins are visiting us."),
       ("Zeynep", "Yes, I’d love to! Can I bring my brother?"), ("Emre", "That sounds fun, but I’m busy. I must finish my project. Maybe another time?")]
GUN = ["Friday", "Saturday", "Sunday"]
PLAN = {"A": [["school", "guitar lesson", ""], ["", "visit my grandparents", ""], ["football match", "", "finish my project"]],
        "B": [["school", "dentist", "cinema with my cousins"], ["swimming", "", "birthday dinner"], ["", "", ""]]}

def sohbet():
    s = '<div style="background:var(--cl);border-radius:3mm;padding:2.6mm;display:grid;grid-template-columns:1fr 1fr;gap:2mm">'
    s += '<div class="bal" style="grid-column:1/3;background:var(--cd);color:#fff;justify-self:end;max-width:88%"><b style="color:#fff">Ada:</b> Hi everyone! Would you like to come to my picnic at Seyhan Park on Saturday at 2 p.m.?</div>'
    return s + "".join(f'<div class="bal" style="background:#fff;border:.25mm solid var(--ck)"><b>{a}:</b> {m}</div>' for a, m in MSJ) + "</div>"

def ajanda(k, x):
    return (f'<div class="kart"><h4 style="font-size:13pt;padding:2mm 3mm">STUDENT {x} · My weekend</h4><div style="padding:3mm">' + k.t(["", "Morning", "Afternoon", "Evening"],
        [[f"<b>{g}</b>"] + [h or '<span style="color:#157a45;font-weight:700">free</span>' for h in r] for g, r in zip(GUN, PLAN[x])], [16, 28, 28, 28], 13)
        + '<p style="margin:2.5mm 0 0"><b>Don’t show this card to your partner.</b> Invite your partner to do something in your free time. When you can’t say yes, use the reason on your card.</p></div></div>')

def sayfalar(k):
    c = k.c
    bant = ust("GRADE 8", "ENGLISH", "Activity · Unit 1 Friendship · Pair work · 35 minutes", AD, None if k.o else ("Name", "Class / Date"))
    s1 = ('<div class="amac"><b>Aim:</b> To find out how people accept and refuse an invitation politely, and to use it with a partner.</div>'
      '<div><p style="margin:0">Ada is planning a picnic. She writes to six friends. Read their answers.</p></div>' + resim('ING8_E81SI1_E1', 54, 'top') + sohbet())
    ev, ha = "✓", "✗"
    s1 += k.g(1, "LOOK AT THE EXAMPLES", "Complete the table. The first line is an example.", k.t(["Friend", "Coming? (✓ / ✗)", "Which words tell you?", "What else does the friend write?"], [
        ["Kaan", "<i>✓</i>", "<i>Sure, that sounds great!</i>", "<i>an offer: he will bring sandwiches</i>"],
        ["Elif", c(ha), c("I’d love to, but I can’t."), c("a reason (swimming race) and a new day")],
        ["Deniz", c(ev), c("Awesome!"), c("a question about the time")],
        ["Can", c(ha), c("Sorry, I can’t make it."), c("a reason (his cousins are visiting)")],
        ["Zeynep", c(ev), c("Yes, I’d love to!"), c("a question about her brother")],
        ["Emre", c(ha), c("That sounds fun, but I’m busy."), c("a reason (his project) and “another time”")]], [12, 16, 33, 39], 9.6))
    s1 += k.g(2, "FIND THE RULE", "Look at your ✗ lines again. What do all three friends do when they say “no”? Write your rule.", k.y(
        "They start with kind words (Sorry / I’d love to, but… / That sounds fun, but…). Then they give a reason. Two of them also suggest another time, but this is not in every answer.", 3, 9))
    s2 = k.g(3, "TEST YOUR RULE", "Three more answers come. Does each one follow your rule? Write why or why not.", k.t(["Answer", "Follows my rule?", "Why? / Why not?"], [
        ["<b>Efe:</b> No, I can’t.", c("No"), c("There are no kind words and no reason.")],
        ["<b>Selin:</b> I’m afraid I can’t. I have a dentist appointment.", c("Yes"), c("“I’m afraid” is polite, and there is a reason.")],
        ["<b>Mina:</b> I’d love to, but I have a guitar lesson at 2.", c("Yes"), c("She doesn’t write “I can’t”, but “but” and the reason show it.")]], [40, 18, 42], 11, (0,)))
    s2 += k.g(4, "MAKE IT KIND", "Efe is a good friend, but his answer isn’t kind. Write a better answer for him.", k.y("Example: Sorry Ada, I’d love to come, but I can’t. I have a basketball match on Saturday. How about next weekend?", 2, 9))
    s2 += k.g(5, "TALK TO YOUR PARTNER", "Take card A or card B. Invite your partner for different times until you find a time when you are both free. Take notes.",
        '<div class="kr" style="margin-bottom:2.4mm"><div class="bal" style="background:var(--cl)"><b>Invite:</b> Would you like to…? · Shall we…? · How about…?</div><div class="bal" style="background:var(--cl)"><b>Answer:</b> Use the kind words and the rule from tasks 1 and 2.</div></div>' +
        k.t(["Who invites?", "What and when?", "Yes or no?", "Reason"], [
          [c("A"), c("a film on Friday evening"), c("no"), c("cinema with cousins")], [c("B"), c("a bike ride on Saturday afternoon"), c("no"), c("visit grandparents")],
          [c("A"), c("a walk on Sunday afternoon"), c("yes"), c("–")], ["", "", "", ""]][:3 if k.o else 4], [16, 38, 16, 30], 10) +
        f'<p style="margin:3mm 0 0"><b>Our plan:</b> We are both free on {c("Sunday", "________________")} in the {c("afternoon", "________________")}. We are going to {c("(pairs decide)", "______________________________")}.</p>')
    afis = '<svg viewBox="0 0 300 150" style="width:100%"><rect x="2" y="2" width="296" height="146" rx="10" fill="#fff8e6" stroke="#e0a72e" stroke-width="2"/>' + "".join(
        f'<path d="M{x} {y-17}L{x+13} {y}L{x} {y+20}L{x-13} {y}Z" fill="{f}" stroke="#333" stroke-width=".8"/><path d="M{x} {y-17}V{y+20}M{x-13} {y}H{x+13}" stroke="#333" stroke-width=".7"/><path d="M{x} {y+20}q9 10 0 18t2 16" fill="none" stroke="#333" stroke-width=".9"/>' for x, y, f in ((34, 40, "#d63a3a"), (266, 52, "#2563eb"))) + \
        '<text x="150" y="38" font-size="19" font-weight="700" text-anchor="middle" fill="#8a4b00">KITE FESTIVAL</text><text x="150" y="60" font-size="13" text-anchor="middle">Sunday · 3 p.m. · Seyhan Park</text><text x="150" y="92" font-size="13" text-anchor="middle">Would you like to come with us?</text><text x="150" y="112" font-size="13" text-anchor="middle">Please write to me today.</text><text x="150" y="134" font-size="13" font-weight="700" text-anchor="middle">Ayşe</text></svg>'
    s2 += k.g(6, "BEFORE YOU GO", "You get this invitation, but you already have a plan with your partner at that time. Write your answer to Ayşe.", '<div class="f"><div>' + afis + '</div><div>' + k.y(
        "Example: Hi Ayşe! That sounds great, but I can’t come on Sunday afternoon. I’m going to go for a walk with Deniz. Maybe another time?<br><b>Needed:</b> kind words + a reason about the plan. A new time is a plus.", 5, 8.5) + "</div></div>")
    if not k.o: s2 += '<div class="amac"><b>Check yourself:</b> I can invite a friend ☐ &nbsp; I can say “no” kindly ☐ &nbsp; I can give a reason ☐</div>'
    s3 = f'<p style="margin:0"><b>Speaking cards for task 5.</b> Cut along the line. Give one card to each student.</p>{ajanda(k, "A")}<div style="border-top:.5mm dashed #777;margin:5mm 0"></div>{ajanda(k, "B")}'
    L = [(bant, s1), (None, s2), (None, s3)]
    if k.o:
        h = lambda b, i: f"<section><h3>{b}</h3>{i}</section>"; li = lambda *x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
        L.append((ust("8. SINIF", "ÖĞRETMEN SAYFASI", "E8.1.SI1 · E2 Yapılandırma (konu sırasında)", AD, None),
          '<div class="amac"><b>E8.1.SI1</b> Students will be able to interact with reasonable ease in structured situations and short conversations involving accepting and refusing an offer/invitation, apologizing and making simple inquiries.</div><div class="iki">' +
          h("Hazırlık", "<p>Son sayfadaki kartları ikili sayısı kadar çoğaltıp kesiniz. Kuralı baştan söylemeyiniz; öğrenci 2. görevde kendisi yazacak.</p>") +
          h("Uygulama", li("10 dk: 1 ve 2. görev. Önce tek başına, sonra ikili karşılaştırma.", "7 dk: 3 ve 4. görev.", "12 dk: 5. görev. Kartlar gizli tutulur, konuşma İngilizce yapılır.", "6 dk: 6. görev, çıkış yanıtı.")) +
          h("5. görevin cevabı", "<p>İki kartta birden boş olan tek zaman <b>pazar öğleden sonradır</b>. Tablodaki konuşmalar örnektir; davet sırası ve sayısı ikiliye göre değişir.</p>") +
          h("Kabul edilen farklı yanıtlar", li("2. görev: Kural Türkçe düşünülüp basit İngilizceyle yazılabilir: “say sorry + give a reason”.", "2. görev: “They suggest another time” kuralın parçası sayılmaz, çünkü Can bunu yapmıyor. İsteğe bağlı bir ek olarak kabul ediniz.", "3. görev: Efe için yalnız “no reason” yazan öğrencinin yanıtı yeterlidir.")) +
          h("Olası yanılgılar ve sorulacak soru", li("“I’d love to” görünce kabul sanmak. Sorunuz: Elif’in cümlesinde “but”tan sonra ne geliyor?", "“Sorry” demenin yettiğini sanmak. Sorunuz: Can’ın mesajından ikinci cümleyi silsek Ada ne düşünür?", "“I’m busy” yazıp nedeni atlamak. Sorunuz: Emre neden meşgul?")) +
          h("Destek", "<p>5. görevde konuşma kalıplarını tahtada bırakınız: “Would you like to … on …?”, “Sorry, I can’t. I have …”.</p>") +
          h("Zenginleştirme", "<p>İkililer üçüncü bir arkadaş için yeni bir kart hazırlasın; öyle ki üçü birden yalnız bir zamanda boş olsun.</p>") +
          h("İsteğe bağlı puanlama", "<p>Kuralı bulma 3, kuralı sınama 3, konuşma 3, çıkış yanıtı 3; toplam 12 puan. Konuşmada akış ve anlaşılırlık ölçülür, küçük dil hataları puan kırmaz.</p>") +
          h("Dayanak", "<p>2018 İngilizce programı, 8. sınıf 1. ünite, E8.1.SI1. Kişiler ve olaylar kurgudur.</p>") + "</div>"))
    return L
