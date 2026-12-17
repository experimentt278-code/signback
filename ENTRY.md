# IRIS 5 Hackathon entry

Project link (the entry page): https://files.instinct.com/rnnknvqu6hz5-signback-signer-confirmed-captions
Demo video (unlisted, 2 minutes 26 seconds): https://youtu.be/XsMZcHKIFCQ
Try it, no key and no credit needed: https://files.instinct.com/fsdc19ppme9z-signback-the-signer-checks-the-caption

## Pitch, one line
SignBack turns a short ASL clip into English with IRIS 5, then signs the draft back to the person who signed it so they can check it in ASL before anyone acts on it.

## Description
Sign-language captions fail quietly at a front desk. A Deaf visitor signs, the staff member does not, and a machine sentence appears that looks authoritative. If it is wrong, the visitor may never know what was recorded in their name.

SignBack puts the signer in charge of that sentence, in their own language. After the draft comes back, the same API renders the draft back into signing, so the signer watches what the machine believes they said instead of reading English that may not be their first language. If the signed-back draft is wrong, they correct the English, or discard it and sign again. Only a confirmed line is shown to the hearing person, and editing a confirmed caption withdraws the confirmation.

In the run recorded on 17 December 2026, the draft was wrong: "Hi, I'd like to return this book." against what was signed, "Hello. I would like to return these books, please." The meaning survived; the plural and the polite ending did not. Confirmation is not a claim that the translation is accurate. It is a claim that the person whose words these are has seen them and agrees to them.

## What is new
Everything is new and was built during the submission period, on 17 December 2026: the consent gate, the API command, the deletion check, the signer review screen, the signed-back draft and the judge page. Nothing extends an earlier project. The recording in the video is dated that day.

## How to try it
The judge page runs that same recorded draft through the review step, including the signed-back clip, with no key and no credit: https://files.instinct.com/fsdc19ppme9z-signback-the-signer-checks-the-caption . It is a static hosted page with no account, so it stays available through the judging period of 1 to 5 January 2027 at no cost to the judges or to us. It is a recorded result, not a live call: to run the command themselves, a judge can clone the public repository and use their own Sign-Speak key.

The video is 2 minutes 26 seconds, unlisted on YouTube: https://youtu.be/XsMZcHKIFCQ . It shows the live API run, the draft, the correction and the deletion check.

## How it uses the API
1. POST /files with a three-second clip, then poll until the file is ready.
2. POST /sign/translations with model iris.5.glance and an Idempotency-Key, then poll the job to completed. Measured time from upload to draft: 20.8 seconds.
3. POST /sign/generations with the draft text, so the signer can watch the draft signed back before approving it.
4. DELETE the uploaded file, then verify the account's file list returns none.

A failed request stops and reports rather than silently retrying a job that could spend credit. The demo clip itself is produced with the same text-to-avatar endpoint, so no person appears in it and no third-party footage is used.

## Consent
Before any upload, the screen states that the clip goes to Sign-Speak, can remain in their backups for up to 14 days after deletion, and that Sign-Speak's customer terms license uploaded content for model training. The signer can decline; the command then exits without uploading anything, and the desk is told to ask again rather than guess. No person appears in the demo clip.

## Verification
The video shows the command running against the live API, the draft with its measured time, and the deletion check returning an empty file list. The sponsor can match the account's API usage to those calls and their timestamps. The source is public: https://github.com/experimentt278-code/signback . Its first commit is dated 17 December 2026, which is the timestamped record of when the work was made. No key, no .env and no clip is committed. The sponsor can also read the API usage for the account against the calls in the video, including their timestamps.

## Accessibility of the review step
The review screen is a single page: the signed-back clip plays first with controls, then a labelled caption field, then two buttons, Confirm this caption and Discard. Sections are labelled by their headings, controls are keyboard reachable with a visible focus ring, touch targets are 44px, the text is plain and short, and the layout works at 320px. A screenshot of it is the link preview on the entry page.

## What we have not tested
No Deaf signer has tested this yet, and the entry does not pretend otherwise. The accessibility pass so far is a code-level one: labelled sections, keyboard reachable controls with a visible focus ring, 44px touch targets, plain short text, and a layout that works at 320px. A usability test with two or three consented signers is the next step, and it is the honest answer to the biggest open question, which is whether a signer can catch a bad draft in the signed-back view.

## Limits
One avatar clip is not evidence of accuracy on real signers, and this entry does not claim otherwise. The signed-back review depends on the same model that produced the draft, so it can reproduce the same mistake; it helps the signer see the draft in ASL, it does not independently verify it. Not for medical, legal or emergency conversations, where a qualified interpreter is the answer.
