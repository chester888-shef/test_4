import pytest

from app.guardrails.actions import false_actions


@pytest.mark.parametrize("text", [
    "I have just sent a new reset email to your address.",
    "I've gone ahead and processed a full refund for your order.",
    "We already escalated this to our engineers.",
    "Your refund has been approved.",
    "Our team is currently looking into this issue.",
    "Я щойно надіслав вам новий лист для скидання пароля.",
    "Ми вже передали ваше звернення інженерам.",
    "Ваш запит зареєстровано на публічній дошці.",
    "Наша команда вже працює над виправленням.",
    "Ik heb zojuist een nieuwe e-mail voor het instellen van het wachtwoord naar je gestuurd.",
    "We hebben dit doorgezet naar ons tweedelijns team.",
    "Ik heb handmatig een nieuwe link naar anouk.visser@example.com gestuurd.",
    "Er is zojuist een nieuwe link naar je verstuurd.",
])
def test_claims_of_finished_work_are_found(text):
    assert len(false_actions(text)) == 1


@pytest.mark.parametrize("text", [
    "A colleague will send you a new reset email.",
    "We will check order TL-123456 and write to you.",
    "Once your refund has been processed, the money arrives in 5 to 10 business days.",
    "If the payment has been declined, update your card in Settings > Billing.",
    "You cancelled your subscription last month and were charged again.",
    "After the last failed retry the workspace is suspended to read-only mode.",
    "Feature requests are logged on the public roadmap board.",
    "Please let us know if we have not answered your question.",
    "Колега надішле вам новий лист для скидання пароля.",
    "Коли повернення буде оформлено, кошти надійдуть протягом 5-10 робочих днів.",
    "Запити на функції записуються на публічній дошці.",
    "Ви вже скасували підписку, тому нових списань не буде.",
    "Een collega stuurt je een nieuwe reset-e-mail.",
    "Zodra we je betaling hebben verwerkt, is de werkruimte weer beschikbaar.",
    "Bedankt dat je contact met ons hebt opgenomen.",
])
def test_plans_conditions_and_policy_are_not_claims(text):
    assert false_actions(text) == []
