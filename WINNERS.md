# What won before, and where we stand

## 1. Sign-Speak's own hackathon record: nothing to copy
Checked 17 Dec 2026. IRIS 5 is Sign-Speak's first developer hackathon. Their blog lists only the 2 Dec 2026 IRIS 5 release notes and the 12 Dec 2026 pre-registration post; there is no earlier edition and no published winners. Their hackathon page and rules describe the API as "opening to individual developers" for the first time.

What Sign-Speak itself has won is a different genre, a startup pitch competition, not a dev hackathon: Sign-Speak Inc took a top award at the LATINX Launchpad pitch competition (https://hipfunds.org/lxl-socal-winners/) and has pitched in the CTA Foundation competition at CES. Useful for how the company talks about itself, not for what their judges reward.

Conclusion: no "what won last time" evidence exists from this sponsor. Anyone claiming otherwise is guessing.

## 2. Comparable ASL hackathon winners that do exist
1. DACTYL, 1st place and $5,000 at MorganHacks 2026 (20 teams, MLH event; winners list https://www.hackladder.com/e/morganhacks-2026 ; project https://morganhacks-2026.devpost.com/project-gallery). Bidirectional ASL glasses: signs to speech, speech back to captions on the signer's glasses. The team built a custom dataset of 300 sign videos (about 12 hours of signing), spent the weekend on latency "so the translation felt like a real conversation", used an LLM to turn recognised signs into natural sentences, and tuned it to Nigerian conversational English. One member owned the pitch. Source: https://www.linkedin.com/posts/tomisin-adebari_morganhacks2026-dactyl-accessibilitytech-activity-7449926987634266113-OBCd
2. SignSpeak, 1st place at SS12 Code for a Cause 2026 (Northrop Grumman and Tatum Games sponsored). Built in 24 hours: a temporal CNN reading gestures across frames into sign tokens, assembled into fluent English, plus speech. Source: https://www.linkedin.com/posts/anita777_hackathon-asl-computervision-activity-7434338397973835777-TISS
3. SignSpeak, sponsor prize at HackTheGap 2025: real-time signs to text and speech. Source: https://www.linkedin.com/posts/mahendra-vishnu-1404_hackthegap-hackathon2025-signspeak-activity-7303139901980426242-91fp
4. Not verified as a winner: "Sign-Speak: No voice unheard" on Devpost, AR glasses translating ASL into speech (https://devpost.com/software/sign-sight-no-voice-unheard). A student team named their project after the company, which shows how crowded this space is.

## 3. What made those win
- A tangible artefact you can see working in three seconds: glasses, a camera conversation, a voice.
- One measurable engineering claim, usually latency, backed by a custom dataset the team can describe.
- One story about one person, told in the first minute.
- A named pitch owner on the team; the write-up leads with the human problem, not the stack.

## 4. Where SignBack stands against this rubric
Has:
- A defensible 30% impact story that the translator entries do not have: a machine caption is a draft until the Deaf person confirms it, so a bad translation cannot be quoted as fact at a front desk.
- A real consent gate, which the rules require and most entries will treat as a checkbox.
- Honest failure states and deletion of the uploaded file.

Missing, plainly:
- Real recognition proof. An avatar clip is a weaker demonstration than a human signer, and judges can tell.
- Numbers. No measured time to caption, no edit rate against a reference text, no proof the file was deleted.
- A judge-trial route that works without our key.
- The 3-minute demo with a named desk and a named person's problem.
- Any accessibility audit evidence beyond my own pass.

## 5. What closes the gap
1. One consented clip, or a clearly licensed ASL dataset clip, so the demo shows a real signer being recognised. Consent copy already states the licence and retention plainly.
2. Three measured numbers on that clip: seconds to draft, words changed by the reviewer, and confirmation that DELETE returned and GET then 404s.
3. A hosted judge trial: a public page that runs a canned result, plus the repo, so judges can try it in January without our key.
4. A 3-minute demo shot to a script, with the desk story first.
5. A short accessibility statement: keyboard path, focus order, contrast, 320px layout.
