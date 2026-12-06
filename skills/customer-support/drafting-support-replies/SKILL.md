---
name: drafting-support-replies
description: Drafts an accurate, well-pitched reply to a customer support ticket using only the policy and product knowledge the agent provides. Use when a support agent, customer service representative or founder working the inbox needs a reply to an email, chat or ticket, wants to acknowledge the issue, answer every question, set clear next steps and match the customer's tone, and must avoid promising refunds, policies, timelines or features that have not been confirmed.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Drafting support replies

Helps a support agent write a reply that answers what the customer actually asked, in a tone that fits them, using only facts the agent has supplied. Anything the draft cannot support from the source material is flagged for the agent to check, not filled in.

## When to use

- A ticket, email or chat needs a reply and the agent wants a solid first draft.
- The customer asked several things and the agent wants to be sure each is answered.
- The answer is a "no" or a partial yes and needs careful wording.
- The agent wants to adjust the tone of a reply they have already written.

## When not to use

- The customer is very angry, distressed or threatening. Use a de-escalation approach and the company's safety policy first.
- The ticket needs investigation by another team. Write an escalation summary, then a short holding reply.
- Legal threats, regulator complaints, data access or deletion requests, chargebacks or security incidents. Follow the company's process for those; most have set wording and owners.

## Inputs to ask for

1. The customer's message, and earlier messages in the thread if relevant.
2. The relevant policy, help article, macro or internal guidance, pasted in.
3. Account facts the agent has checked: plan, order status, what the system shows. Anonymised.
4. What the agent can actually offer or do (and what needs approval).
5. The outcome the agent intends: yes, no, partial, need more information, escalated.
6. Channel, and any house style (greeting, sign-off, use of first names, length).

## Steps

1. **List every question and request.** Customers often ask two or three things in one message, and the second one is the one that gets missed. Number them for the agent.
2. **Read the temperature.** Note how the customer feels and how they write: formal or casual, brief or detailed, first language or not, how many times they have contacted already.
3. **Check what the sources support.** For each item, find the answer in the material provided. If the answer is not there, do not guess. Insert `[CHECK: ...]` in the draft and tell the agent what to confirm.
4. **Lead with the outcome.** Put the answer or decision near the top, after a short acknowledgement. Customers should not have to read three paragraphs to find out whether they are getting a refund.
5. **Write the reply.**
   - Greeting in the house style.
   - One sentence acknowledging their specific problem, in their terms. Avoid stock lines such as "I understand your frustration".
   - The answer to each question, in the order they asked.
   - Steps as a numbered list if there are more than two.
   - Next steps: who does what, and by when. Give a timeline only if the agent has confirmed it. If not, commit only to when the agent will next update them, and only if the agent agrees to that.
   - A short close that leaves the door open.
6. **Say no well.** Give the reason in a sentence, without hiding behind "policy". Offer what is possible instead. Do not blame the customer, another team or a supplier.
7. **Match the tone.** Formal customers get formal replies; relaxed customers get warmer ones, still professional. Frustrated customers get fewer pleasantries and more action. For readers working in a second language, use short sentences and avoid idioms.
8. **Never invent.** No refunds, credits, discounts, exceptions, features, release dates or fix dates that the agent has not confirmed. Never ask for passwords or full card numbers. Keep internal notes and system names out of the customer reply.
9. **Self-check.** Every question answered; every fact traceable to the sources; no unapproved commitments; reads well on a phone; every `[CHECK]` listed for the agent.

## Output format

```markdown
**Questions found:** 1. ... 2. ...

**Draft reply**
...

**Check before sending:**
- [CHECK] items and anything inferred rather than sourced

**Internal note (optional):** what was done and why, for the ticket record
```

## Example

**Input:** Customer: "I've been charged twice this month and I want to cancel. This is ridiculous." Agent provides: billing shows one successful charge and one failed attempt; failed attempts can show as pending and are released by the customer's bank; cancellation takes effect at the end of the current billing period; no partial refunds. Agent can cancel now.

**Output (abridged):**

**Questions found:** 1. Why two charges. 2. Cancel the subscription.

**Draft reply**
Hi [first name],

I have checked your account. Only one payment was taken this month. The second item you can see was a payment attempt that failed, and it is showing as pending with your bank. Your bank will release it; we are not able to speed that up, but they can confirm the timing if you contact them.

I have cancelled your subscription as you asked. You will keep access until the end of your current billing period on [date], and you will not be charged again.

If the pending amount has not cleared by [CHECK: timeframe from the billing team], reply here and I will look into it with you.

[Agent name]

**Check before sending:** the date the billing period ends; whether there is a confirmed timeframe for pending authorisations to clear.

## Limits and safety

- The reply is only as accurate as the sources the agent provides. The agent is responsible for checking it before sending.
- Do not commit the company to anything that has not been approved: money, exceptions, dates or features.
- Follow the company's rules on using AI tools with customer data. Remove names, email addresses, phone numbers, addresses, order and payment details before pasting, or use only an approved tool.
- Legal, regulatory, security and data protection requests go through the company's own process, not a drafted reply.
