# SignBack: the entry, the demo, the judge trial

## 1. What we are doing that matches the programmes that win
Studied: DACTYL (MorganHacks 2026, 1st, $5,000), SignSpeak (SS12 Code for a Cause 2026, 1st), SignSpeak (HackTheGap 2025, sponsor prize), the CTA Foundation Pitch Competition (accessibility, CES; 2026 grand prize to .lumen for assistive glasses), and the Devpost accessibility rounds (Hack-ccessible, Hacks4Access).

What those winners have in common:
- One person and one situation, named in the first thirty seconds.
- Something visible working immediately: glasses, a conversation, a voice.
- One engineering claim with a number behind it, usually latency, backed by data they built themselves.
- A product shape, not a demo script: a screen a real worker would use.
- A presenter who owns the pitch.

What we already match: a real situation (a community desk), a product-shaped screen, a working API call, and a story no translator entry will have, which is that the Deaf person confirms before anything is treated as fact.

What we are missing: a number we can defend, a real signer, and the video.

## 2. The entry
SignBack: a signer-reviewed caption handoff for a community front desk.

The command takes one short ASL clip with an explicit consent step, sends it to Sign-Speak iris.5.glance, polls the job, deletes the uploaded file, and writes a draft. The draft opens in a review screen where the signer can correct, confirm or discard. Nothing is shown to the hearing person as fact until the signer confirms, and editing a confirmed caption withdraws the confirmation.

New work during the submission period: the whole thing, built 17 December 2026. The API call path, the consent gate, the deletion, and the review screen are all new.

Why it should score:
- Impact 30%: it stops a machine misquote from becoming a fact at a desk where a Deaf person cannot hear the mistake.
- Technical 25%: real upload, real iris.5.glance job, verified deletion (file list returns zero after the run), no automatic POST retry, honest failure states.
- Innovation 20%: the review gate is the product. Everyone else ships a translator.
- Accessibility 15%: labelled sections, 44px targets, keyboard path, plain language, works at 320px.
- Demonstration 10%: the demo is built around one correction.

## 3. What the demo shows, three minutes
0:00 The desk: a Deaf visitor, a staff member who does not sign, and a caption that could be wrong.
0:20 The consent screen, in the words the person actually sees, including that the clip goes to Sign-Speak and may be retained.
0:40 The run: clip in, draft out, with the measured time on screen.
1:05 The correction: our avatar clip's real draft ("Hi, I'd like to return this book.") against what was signed ("Hello. I would like to return these books, please."). The signer fixes it and confirms.
1:45 What happens when the signer rejects: nothing is handed over.
2:00 The deletion proof: file list empty after the run.
2:15 What this does not prove: one avatar clip does not establish recognition accuracy on real signers, and it is not for medical, legal or emergency use.
2:30 Close on the desk, confirmed text in hand.

## 4. What a judge can try without our key
A public page that runs a recorded result through the same review screen, plus the repository. The page never calls the API, so it costs nothing and cannot leak the key; it shows the exact states a judge would see. The repository carries the command, the consent copy and the verification script. Judging runs 1 to 5 January; the page stays up through then.

## 5. Numbers we will measure before submitting
- Seconds from upload to draft, on one clip (20.8 s on 17 December).
- Words the reviewer changes between draft and confirmed text.
- Deletion confirmed: file list count after the run (0).
- Accessibility: keyboard path, focus order, contrast, 320px layout.

## 6. Timing
Submit no later than 28 December, ahead of the 31 December 23:59 ET close and well before the last-minute crowd.

## 7. Status, 17 December 2026
- Live run done: avatar clip in, iris.5.glance draft out in 20.8 s, uploaded file deleted, file list returns none.
- Judge trial published: https://files.instinct.com/fsdc19ppme9z-signback-the-signer-checks-the-caption (anyone with the link), exercised in a browser: edit, confirm, discard and review-again all behave.
- Licence question settled: see LICENCES.md. The avatar clip is the only candidate that clears both the copyright bar and the person bar.
- Remaining: the walkthrough video of the live call, the entry text, and submission by 28 December.
