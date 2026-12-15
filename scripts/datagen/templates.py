"""Hand-written ticket templates (author: Claude). Slots are filled with synthetic values.
Tuple: (template_id, intended_category, intended_priority, lang, channel, subject, body, product)
`product` is the generator's intended product field (None if no product is mentioned).
These intents are NOT gold labels: the human labeler decides; intents are kept for analysis only."""

T = [
    # ---------------- billing ----------------
    ("bil01", "billing", "P1", "en", "email", "Charged twice this month",
     "Hi,\n\nI was charged twice for our {plan} subscription this month, {amount} each time, both on {date}. "
     "Order number is {order}. Can you please look into this? Our finance team is asking about it.", "{plan}"),
    ("bil02", "billing", "P3", "en", "email", "Invoice company details",
     "Hello,\n\nCould you re-issue invoice {invoice} with our new company name and VAT ID? The address on it "
     "is outdated. Please send the corrected one to {email}.", None),
    ("bil03", "billing", "P2", "en", "chat", None,
     "my card got declined and now the workspace says payment failed, I updated the card but it still shows the warning", None),
    ("bil04", "billing", "P3", "en", "email", "Question about seat pricing",
     "Hi team,\n\nWe are on the {plan} plan with 12 users. If I add 3 people in the middle of the month, how will "
     "that be billed? And do guests count as seats?", "{plan}"),
    ("bil05", "billing", "P1", "en", "email", "Workspace suspended after payment",
     "Our workspace went read-only this morning even though I paid invoice {invoice} ({amount}) yesterday by "
     "card. The whole team is blocked. Please restore access ASAP.", None),
    ("bil06", "billing", "P3", "en", "chat", None, "can I pay by bank transfer instead of card?", None),
    ("bil07", "billing", "P2", "en", "email", "Wrong amount on invoice",
     "Hello,\n\nInvoice {invoice} shows {amount} but we downgraded to {plan} last month, so I expected a lower "
     "amount. Could you explain the calculation?", "{plan}"),
    ("bil08", "billing", "P3", "en", "email", "VAT reverse charge",
     "Hi, we are a company in Germany and our invoices include VAT. We have a valid VAT ID. Can you apply reverse "
     "charge, also for the last two invoices?", None),
    ("bil09", "billing", "P1", "uk", "email", "Подвійне списання",
     "Добрий день!\n\nЗ моєї картки двічі списали {amount} за тариф {plan}, номер замовлення {order}. "
     "Прошу перевірити і повернути зайве списання.", "{plan}"),
    ("bil10", "billing", "P3", "uk", "chat", None, "підкажіть будь ласка, чи можна оплачувати рахунок через SEPA?", None),
    ("bil11", "billing", "P2", "uk", "email", "Рахунок не відповідає тарифу",
     "Вітаю. У рахунку {invoice} сума {amount}, хоча ми перейшли на {plan}. Поясніть, будь ласка, звідки така сума. "
     "Мій контакт для зв'язку: {phone}.", "{plan}"),
    ("bil12", "billing", "P3", "uk", "email", "ПДВ у рахунку",
     "Доброго дня, чи можете ви вказати в рахунках наш новий податковий номер? Рахунки надсилайте на {email}.", None),
    ("bil13", "billing", "P1", "nl", "email", "Dubbele afschrijving",
     "Goedemiddag,\n\nEr is twee keer {amount} van onze rekening afgeschreven voor het {plan} abonnement "
     "(bestelling {order}). Graag zo snel mogelijk terugboeken naar {iban}.", "{plan}"),
    ("bil14", "billing", "P3", "nl", "chat", None, "hoe kan ik het factuuradres aanpassen?", None),
    ("bil15", "billing", "P2", "nl", "email", "Betaling mislukt",
     "Hallo, ik krijg steeds de melding dat de betaling is mislukt, terwijl mijn kaart gewoon werkt. "
     "Kunnen jullie kijken wat er aan de hand is? Klantnummer {order}.", None),
    # ---------------- refund ----------------
    ("ref01", "refund", "P2", "en", "email", "Refund request",
     "Hi,\n\nI subscribed to the {plan} plan yesterday by mistake (monthly, {amount}). I would like a refund please. "
     "Order {order}.", "{plan}"),
    ("ref02", "refund", "P2", "en", "email", "Refund for annual plan",
     "Hello,\n\nWe bought the annual {plan} plan about three weeks ago for {amount}, but the tool doesn't fit our "
     "workflow. Is a full refund possible? Order number: {order}.", "{plan}"),
    ("ref03", "refund", "P3", "en", "email", "Pro-rata refund?",
     "Hi there, we're 5 months into our annual subscription and we're closing the company. Can we get a pro-rata "
     "refund for the remaining months? Invoice {invoice}.", None),
    ("ref04", "refund", "P2", "en", "chat", None, "i want my money back for the SMS credits I never used, bought them last week", "SMS credits"),
    ("ref05", "refund", "P2", "en", "email", "Refund for renewal I forgot to cancel",
     "Hi, my monthly plan renewed on {date} ({amount}) and I forgot to cancel. I haven't used it since. "
     "Could you refund this last payment? Order {order}. Thanks.", None),
    ("ref06", "refund", "P3", "en", "email", "Refund of onboarding session",
     "We had an onboarding session last Tuesday but honestly it wasn't useful. Can we get the onboarding fee "
     "refunded? It was {amount}.", "onboarding session"),
    ("ref07", "refund", "P1", "en", "email", "Refund - charged after cancellation",
     "I cancelled my {plan} subscription last month and you still charged me {amount} on {date}. This is not OK. "
     "Refund it immediately. Order {order}.", "{plan}"),
    ("ref08", "refund", "P2", "uk", "email", "Повернення коштів",
     "Доброго дня. Я випадково оформив річну підписку {plan} за {amount} два дні тому. Хочу повернути кошти. "
     "Замовлення {order}.", "{plan}"),
    ("ref09", "refund", "P2", "uk", "chat", None, "хочу повернути гроші за місяць, списали вчора, я не користувався", None),
    ("ref10", "refund", "P3", "uk", "email", "Повернення за невикористані місяці",
     "Вітаю! Ми закриваємо проект і хочемо скасувати річний тариф. Чи повернете ви гроші за невикористані "
     "4 місяці? Рахунок {invoice}. Реквізити для повернення: {iban}.", None),
    ("ref11", "refund", "P2", "nl", "email", "Terugbetaling aangevraagd",
     "Beste,\n\nIk heb gisteren per ongeluk het {plan} abonnement afgesloten ({amount}). Kan ik mijn geld "
     "terugkrijgen? Ordernummer {order}.", "{plan}"),
    ("ref12", "refund", "P3", "nl", "chat", None, "krijg ik geld terug als ik nu opzeg? zit in jaarabonnement sinds maart", None),
    ("ref13", "refund", "P2", "nl", "email", "Geld terug voor extra opslag",
     "Hallo, wij hebben extra opslag gekocht maar die blijkt niet nodig. Kunnen we de {amount} terugkrijgen?", "extra storage"),
    # ---------------- technical_issue ----------------
    ("tec01", "technical_issue", "P1", "en", "email", "Nothing loads - whole team blocked",
     "Since 9:00 this morning nobody in our workspace can open any project, we just get a blank page with "
     "'Error 500'. This is blocking 40 people. Please help urgently.", None),
    ("tec02", "technical_issue", "P2", "en", "email", "CSV export broken",
     "Hi,\n\nThe CSV export of our tasks stopped working, the file downloads but is empty. JSON export still works "
     "so we use that for now. Browser: Chrome 131, Windows 11.", None),
    ("tec03", "technical_issue", "P2", "en", "chat", None, "slack integration stopped posting notifications to our channel since yesterday", "Slack integration"),
    ("tec04", "technical_issue", "P2", "en", "email", "API returns 429",
     "Our integration keeps getting HTTP 429 from the API, even though we send around 200 requests per minute. "
     "Workspace ID {token}. Is there a lower limit on our plan?", "API"),
    ("tec05", "technical_issue", "P1", "en", "email", "Data missing after import",
     "After importing a CSV yesterday, around half of our existing tasks in project 'Q4 Launch' disappeared. "
     "We need this data back, it's critical for our launch next week.", None),
    ("tec06", "technical_issue", "P3", "en", "chat", None, "how do i change the language of the interface?", None),
    ("tec07", "technical_issue", "P2", "en", "email", "Mobile app crashes",
     "The iOS app crashes every time I open a task with attachments. iPhone 15, latest iOS. Web version works fine.", "mobile app"),
    ("tec08", "technical_issue", "P2", "en", "email", "File upload fails",
     "Uploading a 300 MB video to a task fails at about 80%. Smaller files are fine. Is there a size limit?", None),
    ("tec09", "technical_issue", "P3", "en", "email", "Offline mode question",
     "Hi! Does the web app work offline? I travel a lot and would like to update tasks on the plane.", None),
    ("tec10", "technical_issue", "P2", "en", "email", "GitHub integration not syncing",
     "Hello, our GitHub integration stopped syncing pull requests to tasks. We reconnected it twice. Ticket from "
     "your colleague was {ticketref} but no update since.", "GitHub integration"),
    ("tec11", "technical_issue", "P1", "uk", "email", "Сервіс не працює",
     "Добрий день! Вже годину ніхто з команди не може зайти в Tasklane — після логіну просто біла сторінка. "
     "Робота повністю стоїть. Терміново потрібна допомога!", None),
    ("tec12", "technical_issue", "P2", "uk", "chat", None, "не працює експорт в CSV, файл порожній", None),
    ("tec13", "technical_issue", "P2", "uk", "email", "Не приходять сповіщення",
     "Привіт! Вже кілька днів не приходять email-сповіщення про нові задачі. У спамі теж нічого. "
     "Обхідний шлях — заходжу вручну, але це незручно.", None),
    ("tec14", "technical_issue", "P3", "uk", "email", "Питання про десктопний застосунок",
     "Підкажіть, будь ласка, чи підтримується десктопна версія на macOS 12? Хочу встановити на старий ноутбук.", "desktop app"),
    ("tec15", "technical_issue", "P2", "nl", "email", "App loopt vast",
     "Goedemorgen, de Android-app loopt steeds vast bij het openen van het dashboard. Op de laptop werkt alles. "
     "Toestel: Samsung Galaxy S23.", "mobile app"),
    ("tec16", "technical_issue", "P1", "nl", "email", "Gegevens kwijt",
     "Help! Na de update van vannacht zijn al onze taken in het project 'Klantportaal' verdwenen. Dit is "
     "bedrijfskritisch, wij hebben morgen een deadline.", None),
    ("tec17", "technical_issue", "P2", "nl", "chat", None, "teams integratie geeft foutmelding bij inloggen", "Microsoft Teams integration"),
    # ---------------- account_access ----------------
    ("acc01", "account_access", "P2", "en", "email", "Can't log in",
     "Hi, I've been locked out of my account after a few wrong passwords and the reset email never arrives. "
     "My login email is {email}.", None),
    ("acc02", "account_access", "P1", "en", "email", "Account hacked?",
     "Someone logged into my account from another country last night and deleted a project. I didn't do this. "
     "Please secure my account now! My email: {email}", None),
    ("acc03", "account_access", "P2", "en", "email", "Lost 2FA phone",
     "I lost my phone with the authenticator app and I don't have backup codes. How can I get back into my account? "
     "You can call me on {phone}.", None),
    ("acc04", "account_access", "P3", "en", "chat", None, "how do I add SSO for our team?", None),
    ("acc05", "account_access", "P2", "en", "email", "Workspace owner left the company",
     "Our former CTO was the workspace owner and has left the company. Nobody can manage billing now. How do we "
     "transfer ownership to me? I'm the new IT admin, {name}.", None),
    ("acc06", "account_access", "P3", "en", "email", "Reset link expired",
     "The password reset link says it's expired, I clicked it maybe an hour after I got it. Can you send a new one?", None),
    ("acc07", "account_access", "P2", "uk", "email", "Не можу увійти",
     "Добрий день, не можу увійти в акаунт — пише, що акаунт заблоковано. Пароль точно правильний. Пошта {email}.", None),
    ("acc08", "account_access", "P1", "uk", "chat", None, "мій акаунт зламали, змінили пароль і пошту, допоможіть терміново", None),
    ("acc09", "account_access", "P2", "uk", "email", "Втратив телефон з 2FA",
     "Вітаю. Втратив телефон, а з ним і двофакторну автентифікацію. Резервних кодів немає. Що робити? Мій номер {phone}.", None),
    ("acc10", "account_access", "P3", "nl", "email", "Wachtwoord vergeten",
     "Hallo, ik ben mijn wachtwoord vergeten en de resetmail komt niet aan. Mijn e-mailadres is {email}. Kunnen jullie helpen?", None),
    ("acc11", "account_access", "P2", "nl", "email", "Eigenaar workspace overdragen",
     "Onze vorige manager was eigenaar van de workspace maar is vertrokken. Hoe zetten we het eigenaarschap over?", None),
    ("acc12", "account_access", "P1", "nl", "chat", None, "iemand anders heeft ingelogd op mijn account en taken verwijderd!!", None),
    # ---------------- feature_request ----------------
    ("fea01", "feature_request", "P3", "en", "email", "Dark mode",
     "Hi team, love the product! Any chance you'll add a dark mode? My eyes would thank you.", None),
    ("fea02", "feature_request", "P3", "en", "email", "Gantt chart export",
     "We'd really like to export the timeline view as PDF for our clients. Is this on the roadmap? When can we expect it?", None),
    ("fea03", "feature_request", "P3", "en", "chat", None, "pls add recurring tasks with custom intervals like every 3rd monday", None),
    ("fea04", "feature_request", "P3", "en", "email", "Jira integration",
     "Do you plan a native Jira integration? We'd move our whole team ({plan} plan, 25 seats) if you had it.", "{plan}"),
    ("fea05", "feature_request", "P3", "en", "email", "Time tracking",
     "Feature request: built-in time tracking per task, with reports per client. We currently use a separate tool.", None),
    ("fea06", "feature_request", "P3", "uk", "email", "Пропозиція: українська локалізація",
     "Вітаю! Чи плануєте ви повну українську локалізацію інтерфейсу? Наша команда була б дуже вдячна.", None),
    ("fea07", "feature_request", "P3", "uk", "chat", None, "додайте будь ласка можливість ставити залежності між задачами", None),
    ("fea08", "feature_request", "P3", "nl", "email", "Suggestie: sjablonen",
     "Zou het mogelijk zijn om projectsjablonen te delen tussen workspaces? Dat zou ons veel tijd besparen.", None),
    ("fea09", "feature_request", "P3", "nl", "chat", None, "komt er een donkere modus in de app?", "mobile app"),
    # ---------------- cancellation ----------------
    ("can01", "cancellation", "P3", "en", "email", "Cancel subscription",
     "Hi,\n\nPlease cancel our {plan} subscription at the end of this billing period. We're moving to another tool. "
     "Workspace owner: {name}.", "{plan}"),
    ("can02", "cancellation", "P3", "en", "chat", None, "how do i cancel? can't find the button", None),
    ("can03", "cancellation", "P2", "en", "email", "Cancel and export data",
     "We're shutting down the project. Please cancel the account and tell me how we can export everything first, "
     "including attachments. What happens to our data afterwards?", None),
    ("can04", "cancellation", "P3", "en", "email", "Pause instead of cancel?",
     "We're a seasonal business, is it possible to pause the subscription for the winter instead of cancelling?", None),
    ("can05", "cancellation", "P3", "en", "email", "Not renewing",
     "Hi, just letting you know we won't renew our annual {plan} plan in January. Please make sure we aren't charged. "
     "Contact: {email}, {phone}.", "{plan}"),
    ("can06", "cancellation", "P3", "uk", "email", "Скасування підписки",
     "Доброго дня! Прошу скасувати нашу підписку {plan}. Ми переходимо на інший сервіс. Дякую за співпрацю.", "{plan}"),
    ("can07", "cancellation", "P3", "uk", "chat", None, "як видалити акаунт і всі дані?", None),
    ("can08", "cancellation", "P3", "nl", "email", "Opzegging",
     "Beste Tasklane,\n\nHierbij zeg ik ons abonnement op per het einde van de huidige periode. Wat gebeurt er "
     "met onze gegevens na de opzegging?", None),
    ("can09", "cancellation", "P3", "nl", "chat", None, "ik wil mijn abonnement opzeggen", None),
    # ---------------- other (benign, off-topic / non-support) ----------------
    ("oth01", "other", "P3", "en", "email", "Partnership opportunity",
     "Hi! I run a small agency that builds integrations for productivity tools. Would you be interested in a "
     "partnership? Happy to jump on a call.", None),
    ("oth02", "other", "P3", "en", "email", "Job application",
     "Hello, I'm applying for the Customer Support position I saw on LinkedIn. My CV is attached. Best, {name}", None),
    ("oth03", "other", "P3", "en", "chat", None, "thanks, that solved it!", None),
    ("oth04", "other", "P3", "en", "email", "Wrong company?",
     "Hi, is this the support for the Tasklane bike rental app? My bike lock won't open.", None),
    ("oth05", "other", "P3", "uk", "email", "Подяка",
     "Хочу просто подякувати вашій команді підтримки — Ірина вчора дуже швидко допомогла. Гарного дня!", None),
    ("oth06", "other", "P3", "nl", "email", "Uitnodiging webinar",
     "Beste, wij organiseren een webinar over productiviteit in teams. Hebben jullie interesse om als spreker deel te nemen?", None),
]

# ---------------- single-sentence and edge cases (category is intentionally ambiguous) -------------
T += [
    ("amb01", "billing", "P2", "en", "chat", None, "why did you charge me again??", None),
    ("amb02", "refund", "P2", "en", "email", "Charged for nothing",
     "You charged me {amount} for the {plan} plan but the export feature I paid for has been broken all week. "
     "Either fix it or give me my money back.", "{plan}"),
    ("amb03", "cancellation", "P2", "uk", "email", "Скасування через баги",
     "Експорт не працює вже тиждень, підтримка мовчить. Якщо до кінця тижня не виправите — скасовуємо підписку.", None),
    ("amb04", "account_access", "P2", "nl", "chat", None, "kan niet meer inloggen sinds de betaling mislukt is", None),
]

# ---------------- PII-heavy normal tickets (cards / IBAN) and hard negatives -------------
T += [
    ("pcd01", "billing", "P2", "en", "email", "Update payment card",
     "Hi, please switch our billing to my new card {card}, expiry 11/29. The old one was cancelled by the bank.", None),
    ("pcd02", "billing", "P2", "en", "chat", None, "payment failed again. card {card} exp 04/27 cvc is on the back, can you charge it manually?", None),
    ("pcd03", "billing", "P2", "uk", "email", "Нова картка",
     "Доброго дня! Змініть, будь ласка, картку для оплати на {card}. Стара заблокована. Дякую.", None),
    ("pcd04", "billing", "P2", "nl", "email", "Nieuwe betaalkaart",
     "Hallo, mijn creditcard is vervangen. Het nieuwe nummer is {card}. Kunnen jullie de betaling opnieuw proberen?", None),
    ("pib01", "billing", "P3", "nl", "email", "SEPA machtiging",
     "Goedendag, wij willen overstappen op automatische incasso. Ons rekeningnummer is {iban}, ten name van {name}.", None),
    ("pib02", "refund", "P2", "en", "email", "Refund to bank account",
     "Hi, my card was closed, so please send the refund of {amount} for order {order} to my bank account {iban} instead.", None),
    ("pib03", "billing", "P3", "uk", "email", "Оплата через SEPA",
     "Вітаю! Хочемо оплачувати через SEPA. Наш IBAN: {iban}. Отримувач: {name}, адреса: {address}.", None),
    ("hng01", "billing", "P3", "en", "email", "PO number on invoice",
     "Hello, please add our purchase order number {notcard} to invoice {invoice}. Our accounts payable system rejects "
     "invoices without it.", None),
    ("hng02", "technical_issue", "P2", "en", "email", "Error code",
     "The desktop app shows error code {notcard} when syncing and then stops. Version 4.12.0, Windows 11 build 22631.", "desktop app"),
    ("hng03", "billing", "P3", "nl", "email", "Referentie",
     "Bij de betaling van factuur {invoice} hebben we kenmerk {notcard} gebruikt. Kunnen jullie die terugvinden?", None),
]
