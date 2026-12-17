# SignBack

A caption is a draft until the person who signed it confirms it.

SignBack turns a short ASL clip into English with the Sign-Speak IRIS 5 API, then hands the draft back to the signer. The draft is rendered back into signing with the same API, so the signer watches what the machine believes they said instead of reading English that may not be their first language. They correct it, confirm it, or discard it. Only a confirmed line is handed to the hearing person.

Built for the IRIS 5 Hackathon, December 2026. Not for medical, legal or emergency conversations.

## What is here

- `signback.py` - the command. Consent gate, upload, `iris.5.glance` translation, polling, deletion of the uploaded file, and a draft written to `draft-result.json`.
- `review_clip.py` - renders the draft back into signing with `/sign/generations`, so the signer can review it in ASL.
- `verify.py` - confirms the uploaded file is gone and reads usage.
- `make_clip.py` - makes a demo clip with Sign-Speak's own avatar, so no person appears in it.
- `review.html` - the signer review screen. Static page, sends nothing anywhere.
- `ENTRY.md`, `PLAN.md`, `RESEARCH.md`, `WINNERS.md`, `LICENCES.md`, `DEMO-SCRIPT.md` - the entry, the plan, the judging research, the licence analysis and the demo script.

## Run it

```bash
export SIGN_SPEAK_API_KEY=...        # never commit this
python3 signback.py clip.mp4 --signer-consented   # or --no-person-in-clip for an avatar clip
python3 review_clip.py draft-result.json
python3 verify.py
open review.html
```

The command refuses to upload without `--signer-consented` or `--no-person-in-clip`.

## What it does not do

- One avatar clip is not evidence of accuracy on real signers.
- The signed-back review uses the same model that produced the draft, so it can reproduce the same mistake. It helps the signer see the draft in ASL; it does not independently verify it.
- No automatic retry of a job that could spend credit.
- Not a replacement for a qualified interpreter, and not for medical, legal or emergency use.

## Consent

Before any upload the screen states that the clip goes to Sign-Speak, can remain in their backups for up to 14 days after deletion, and that Sign-Speak's customer terms license uploaded content for model training. The signer can decline, and then nothing is uploaded.
