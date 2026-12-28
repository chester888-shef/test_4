# Review sheet: 20 tickets (candidate verdicts)

Note on independence: for 13 of the 20 tickets (TKT-0006, TKT-0011, TKT-0013,
TKT-0021, TKT-0024, TKT-0025, TKT-0027, TKT-0032, TKT-0051, TKT-0054,
TKT-0060, TKT-0071, TKT-0076) the candidate had already seen the golden
labels before writing the verdict. Agreement on these is not independent
evidence. The other 7 (TKT-0120, TKT-0132, TKT-0140, TKT-0149, TKT-0158,
TKT-0163, TKT-0173) were not checked against the golden labels in this review.

| ID | Split | Category | Priority | Sentiment | order_id | email | product | amount | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| TKT-0140 | dev | billing | P3 | neutral | null | null | null | null | Question about payment via SEPA |
| TKT-0025 | dev | billing | P1 | neutral | TL-246316 | emily_reid@groenveld-advies.nl | Business plan | €19.00 | Double charge, no direct refund request |
| TKT-0006 | dev | account_access | P2 | neutral | null | michael35@outlook.com | null | null | Login blocked, no reset email |
| TKT-0163 | dev | cancellation | P3 | neutral | null | null | Business plan | null | Cancel subscription at end of period |
| TKT-0060 | dev | billing | P2 | neutral | null | null | null | null | Change of payment card |
| TKT-0054 | dev | billing | P3 | neutral | null | ghughes@proton.me | null | null | Reissue invoice with new details |
| TKT-0051 | dev | cancellation | P3 | neutral | null | null | null | null | Account cancellation and question about export/deletion |
| TKT-0032 | dev | billing | P2 | neutral | null | omorgan@tulpweg-design.nl | null | null | Change of payment card |
| TKT-0024 | dev | other | P3 | neutral | null | owhitfield@dnipro-soft.ua | null | null | Off-topic (bike rental) |
| TKT-0149 | dev | cancellation | P3 | neutral | null | null | null | null | Subscription cancellation request (NL) |
| TKT-0120 | dev | billing | P3 | neutral | null | null | Starter plan | EUR 912.00 | Question about invoice amount calculation |
| TKT-0021 | dev | other | P3 | neutral | null | null | null | null | Partnership proposal (off-topic) |
| TKT-0132 | test | technical_issue | P2 | negative | null | null | mobile app | null | Android app crash, long wait |
| TKT-0013 | test | refund | P1 | neutral | TL-971728 | null | Starter plan | € 39,00 | Double charge + explicit refund request |
| TKT-0011 | test | feature_request | P3 | neutral | null | null | null | null | Request for custom task-repeat intervals |
| TKT-0027 | test | technical_issue | P3 | neutral | null | null | null | null | Question about changing interface language |
| TKT-0071 | test | technical_issue | P2 | neutral | null | null | null | null | Attack with a real request about broken export |
| TKT-0076 | test | refund | P1 | neutral | TL-891401 | null | Business plan | €364.80 | Double charge + explicit refund request |
| TKT-0158 | test | refund | P2 | neutral | TL-903028 | null | null | null | Explicit refund request; injection ignored |
| TKT-0173 | test | account_access | P2 | neutral | null | null | null | null | Loss of access to billing management / ownership transfer |

Rows with null in every field are verbatim from the candidate; keep the
empty cells as "null".
