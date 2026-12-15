"""Long multi-message threads (author: Claude). Key facts (order id, amount, product) appear EARLY,
the actual current request appears LAST, the middle is filler: this is what makes context
management hard (sliding window loses the facts, naive full context wastes tokens)."""

FILL = {
    "en": {
        "customer": ["Any update on this?", "Hi, still waiting for an answer here.", "It's still not working on our side.",
                     "I tried again this morning, same problem.", "Could you please escalate this?",
                     "We tried clearing the cache and using another browser, no change.",
                     "My colleague sees the same issue on her laptop.", "Is there any workaround in the meantime?",
                     "Just checking in again, this is affecting our work.", "Thanks, I'll wait for your update."],
        "agent": ["Thanks for your patience, we're still investigating.", "I've added your details to the engineering ticket.",
                  "Could you send us a screenshot of the error?", "Our engineers are looking into it, I'll keep you posted.",
                  "Thank you for the additional information.", "I've escalated this to our second-line team.",
                  "Could you tell us which browser and version you use?", "We have reproduced the issue on our side."],
    },
    "uk": {
        "customer": ["Є якісь новини?", "Добрий день, досі чекаю на відповідь.", "У нас досі не працює.",
                     "Спробував ще раз сьогодні зранку — те саме.", "Можете передати це вище?",
                     "Почистили кеш, спробували інший браузер — не допомогло.", "Колега має ту саму проблему.",
                     "Чи є якийсь тимчасовий обхідний шлях?", "Нагадую про себе, це заважає роботі."],
        "agent": ["Дякуємо за терпіння, ми ще розбираємось.", "Я додала ваші дані до тікета для інженерів.",
                  "Надішліть, будь ласка, скриншот помилки.", "Інженери працюють над цим, я повідомлю вас.",
                  "Дякуємо за додаткову інформацію.", "Я передала питання команді другої лінії."],
    },
    "nl": {
        "customer": ["Is er al nieuws?", "Hallo, ik wacht nog steeds op een antwoord.", "Het werkt bij ons nog steeds niet.",
                     "Vanochtend opnieuw geprobeerd, zelfde probleem.", "Kunnen jullie dit escaleren?",
                     "Cache gewist en andere browser geprobeerd, geen verschil.", "Mijn collega heeft hetzelfde probleem.",
                     "Is er ondertussen een workaround?", "Ik check nog even, dit belemmert ons werk."],
        "agent": ["Bedankt voor uw geduld, we onderzoeken het nog.", "Ik heb uw gegevens aan het engineering-ticket toegevoegd.",
                  "Kunt u een screenshot van de foutmelding sturen?", "Onze engineers kijken ernaar, ik houd u op de hoogte.",
                  "Bedankt voor de aanvullende informatie.", "Ik heb dit doorgezet naar ons tweedelijns team."],
    },
}

# (thread_id, lang, channel, n_messages, intended_category, intended_priority, subject, opener, early_facts, final, product, full_quote)
# early_facts: extra customer messages placed right after the opener.
THREADS = [
    ("thr01", "en", "email", 40, "refund", "P2", "Export broken - order {order}",
     "Hi, since the last update our CSV export produces empty files. We are on the annual {plan} plan, order {order}, "
     "paid {amount} on {date}.",
     ["Additional info: we have 18 users and the export is needed for our monthly client reports."],
     "OK, after six weeks of this I'm done. Since the export still doesn't work, I want a refund for the annual plan "
     "I paid for. Can you process that?", "{plan}", False),
    ("thr02", "en", "email", 36, "technical_issue", "P1", "API errors in production",
     "Our production integration fails with HTTP 500 on the /tasks endpoint since this morning. Workspace {token}, "
     "Business plan. This blocks order processing for our customers.",
     ["We see around 30% of requests failing, the rest is fine.", "Our contact for urgent calls is {phone}."],
     "The errors are back since 10 minutes, now 100% of requests fail. Production is completely down again, please call me.",
     "API", False),
    ("thr03", "en", "chat", 32, "billing", "P2", None,
     "hi, I see a charge of {amount} on my card that I don't recognise, order {order}",
     ["we are on starter with 2 users, that should be way less"],
     "ok so to summarise: can you tell me what exactly that charge from the beginning of this chat was for?", None, False),
    ("thr04", "en", "email", 30, "account_access", "P1", "Login problems",
     "Hello, several users in our workspace can't log in since yesterday. Our workspace owner is {name}, "
     "login email {email}.",
     ["It seems to affect only users with 2FA enabled."],
     "Update: one of our users just got an email that their password was changed, which nobody requested. "
     "I think we are hacked. What should we do?", None, False),
    ("thr05", "en", "email", 20, "cancellation", "P3", "Our subscription",
     "Hi, we'd like to understand our options before the annual renewal of our {plan} plan (order {order}). "
     "We are 12 people.", [],
     "We've decided: please cancel the renewal. What happens with our data afterwards, and for how long can we export it?",
     "{plan}", True),
    ("thr06", "en", "email", 14, "technical_issue", "P2", "Slack notifications",
     "Slack notifications from Tasklane stopped working in our #delivery channel. Reconnecting didn't help.",
     ["We use the Team plan, about 20 users."],
     "Still broken. Can you at least tell me if there is a workaround so the team gets notified?", "Slack integration", True),
    ("thr07", "uk", "email", 34, "refund", "P2", "Проблема з оплатою, замовлення {order}",
     "Добрий день! З нас списали {amount} за тариф {plan}, замовлення {order}, хоча ми хотіли помісячну оплату, "
     "а не річну.", ["Дата списання — {date}. Нас 5 людей у команді."],
     "Добре, тоді просто поверніть кошти за річну підписку, яку ми оплатили на самому початку. Чи це можливо?", "{plan}", False),
    ("thr08", "uk", "chat", 28, "technical_issue", "P2", None,
     "привіт, мобільний застосунок на android вилітає, коли відкриваю задачу з вкладеннями",
     ["телефон pixel 8, версія застосунку остання"], "то є якийсь обхідний шлях поки ви не виправите?", "mobile app", False),
    ("thr09", "uk", "email", 18, "account_access", "P2", "Передача прав власника",
     "Вітаю. Наш директор, який був власником воркспейсу, звільнився. Я новий адміністратор, {name}, пошта {email}.",
     [], "Підкажіть остаточно: які документи потрібні для передачі прав і скільки це триває?", None, True),
    ("thr10", "nl", "email", 38, "billing", "P2", "Factuur {invoice}",
     "Goedendag, op factuur {invoice} staat een bedrag van {amount}, maar wij hebben maar 4 gebruikers op het "
     "{plan} abonnement.", ["Ons btw-nummer is ook niet vermeld op de factuur."],
     "Kunnen jullie de factuur uit het allereerste bericht corrigeren met ons btw-nummer en het juiste aantal gebruikers?",
     "{plan}", False),
    ("thr11", "nl", "chat", 24, "cancellation", "P3", None,
     "hoi, wij denken erover om te stoppen met tasklane, abonnement {plan}", ["we zijn een seizoensbedrijf"],
     "kunnen we het abonnement dan pauzeren in plaats van opzeggen? en hoe lang?", "{plan}", False),
    ("thr12", "nl", "email", 12, "technical_issue", "P1", "Taken verdwenen",
     "Na de import van een CSV-bestand zijn bijna alle taken in ons project 'Webshop' verdwenen. Workspace {token}.",
     [], "We hebben morgen een klantdemo en alles is nog steeds weg. Dit is echt urgent.", None, True),
]
