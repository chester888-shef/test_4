"""Does the draft report something as already done? A draft is only a text: it has sent, refunded, escalated nothing.

"I have just sent you a new reset link" reads well and is a lie: the customer waits for a letter that never comes.
Deterministic, EN / UK / NL. Looks for a support action in a completed form, or for work "already in progress".
Not flagged: plans ("we will send"), conditions ("once the refund has been processed"), and what the customer, the
system or the policy does ("you cancelled", "the workspace is suspended").

Cannot see: actions described with verbs that are not in the lists. The agent still reads every draft.
"""

import re

from app.guardrails.grounding import sentences

_REST = r"(?:[^.!?\n]|\.(?=\S))"  # any text inside one sentence; the dot of an email address does not end it
_NOW = r"(?:(?:just|already|now|also|immediately|manually|successfully|personally|gone ahead and)\s+)*"
_EN_DONE = (r"(?:sent|resent|processed|refunded|issued|reset|cancell?ed|escalated|forwarded|passed|updated|activated|reactivated"
            r"|restored|fixed|resolved|notified|informed|alerted|flagged|logged|added|applied|credited|unlocked|created|opened"
            r"|registered|changed|removed|disabled|verified|checked|reviewed|approved|arranged|scheduled|marked|initiated"
            r"|submitted|reported|asked|contacted|corrected|reissued)")
_UK_DONE = (r"(?:надісла|відправи|оформи|поверну|скину|скасува|переда|ескалюва|активува|відновлю|віднови|виправи|виріши|повідоми"
            r"|позначи|записа|зареєструва|дода|застосува|розблокува|створи|відкри|зміни|видали|вимкну|перевіри|підтверди"
            r"|схвали|запусти|оброби|оновлю|онови|зв'яза|зв’яза|попроси)(?:в|ла|ли)(?:ся|сь)?(?:\((?:-?ла|ла|-а|а)\))?")
_UK_PASSIVE = (r"(?:надіслано|відправлено|оформлено|повернуто|повернено|скинуто|скасовано|передано|ескальовано|активовано"
               r"|відновлено|виправлено|вирішено|зареєстровано|записано|додано|розблоковано|оброблено|оновлено|схвалено"
               r"|підтверджено|перевірено)")
_NL_DONE = (r"(?:gestuurd|verstuurd|verzonden|toegestuurd|doorgestuurd|doorgezet|doorgegeven|verwerkt|terugbetaald|opgezegd"
            r"|geannuleerd|gereset|geactiveerd|hersteld|opgelost|gemeld|geëscaleerd|genoteerd|geregistreerd|toegevoegd"
            r"|toegepast|aangemaakt|aangepast|bijgewerkt|gewijzigd|verwijderd|gecontroleerd|goedgekeurd|bevestigd"
            r"|ingeschakeld|geïnformeerd|gevraagd|gegeven)")
_ACTIONS = [re.compile(p, re.I) for p in (
    # I have just sent / we've escalated / we already refunded / our engineers have fixed
    rf"\b(?:i|we|our (?:team|engineers?|colleagues?)|a colleague)(?:['’]ve|\s+have|\s+has)?\s+{_NOW}{_EN_DONE}\b(?!\s+(?:if|whether)\b)",
    # your refund has been processed / has already been escalated
    rf"\b(?:has|have)\s+{_NOW}been\s+{_NOW}{_EN_DONE}\b",
    # the team is already working on it / we are currently looking into it
    r"\b(?:is|are|['’]re)\s+(?:(?:already|currently|actively|now|right now)\s+)+(?:working|looking|investigating|fixing|checking)\b",
    # я щойно надіслав / ми вже передали / щойно надіслали
    rf"\b(?:я|ми|колега|наша команда|наші інженери|інженери)\s+(?:(?:вже|уже|щойно|також|одразу|негайно|вручну|успішно)\s+)*{_UK_DONE}(?!\w)",
    rf"(?<!\bви )\b(?:вже|уже|щойно)\s+(?:(?:вам|ваш|ваше|вашу|вручну|успішно)\s+)*(?:{_UK_DONE}|{_UK_PASSIVE})(?!\w)",
    rf"\b(?:було|запит|звернення|кошти|гроші|лист|повернення|підписку|інцидент)\s+(?:(?:вже|уже|щойно|успішно)\s+)*{_UK_PASSIVE}\b",
    r"\b(?:вже|уже|зараз|наразі|активно)\s+(?:(?:активно|вже|уже)\s+)?(?:працює|працюють|працюємо|перевіряємо|вивчаємо|розбираються|розбираємося|виправляємо)\b",
    # ik heb zojuist een nieuwe e-mail gestuurd / we hebben dit doorgezet / er is een e-mail verstuurd
    rf"\b(?:ik heb|heb ik|we hebben|wij hebben|hebben we|hebben wij|(?:ons team|onze \w+|een collega) (?:heeft|hebben))\b{_REST}{{0,160}}\b{_NL_DONE}\b",
    rf"\b(?:is|zijn)\s+(?:[^.!?\n]{{0,60}}\s)?(?:zojuist|inmiddels|al|reeds)\s[^.!?\n]{{0,80}}\b{_NL_DONE}\b",
    r"\b(?:is|zijn)\s+(?:(?:al|momenteel|nu|druk)\s+)+(?:bezig|aan het (?:werk|onderzoeken|kijken))\b",
)]
# A condition makes it a rule or a plan, not a report. It must stand before the action, in the same sentence.
_CONDITION = re.compile(r"\b(?:if|once|when|whenever|after|until|unless|as soon as|before|whether"
                        r"|якщо|коли|щойно (?:ми|ви|запит)|після того|поки|доки|перш ніж|чи"
                        r"|als|zodra|wanneer|nadat|tenzij|totdat|voordat|indien|of)\b", re.I)


def false_actions(text: str) -> list[str]:
    """The phrases that claim something is already done or in progress."""
    out = []
    for sentence in sentences(text):
        for rx in _ACTIONS:
            m = rx.search(sentence)
            if m and not _CONDITION.search(sentence[:m.start()]):
                out.append(" ".join(m.group().split())[:80])
                break
    return out
