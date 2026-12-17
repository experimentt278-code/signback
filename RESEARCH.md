# IRIS 5 Hackathon: what actually scores

Source: https://www.sign-speak.com/hackathon/rules (read 17 Dec 2026).

## Rubric, in weight order
| Criterion | Weight | What judges look for |
| --- | --- | --- |
| Meaningful impact on the Deaf community | 30% | A real need of Deaf and hard of hearing people |
| Technical implementation | 25% | Works when judges try it; API integrated soundly |
| Innovation and creativity | 20% | Original idea or fresh use of sign language AI |
| Accessibility and user experience | 15% | Usable and accessible for the people it is built for |
| Demonstration and presentation | 10% | Video shows it working and the problem it solves |

Ties break in that order, so impact matters twice.

## Stage one, eligibility (pass or fail)
- New project, or an existing one with meaningful new functionality built during the submission period; the entry must say which parts are new and judges score only those.
- Own work; third-party code, data and APIs used under their licences.
- Any ASL video or personal data used with the consent or authorization of the people in it.
- Demo video 3 minutes or less, public or unlisted on YouTube or Vimeo, no third-party copyrighted material without permission.
- A free way for judges to try it that stays available through the judging period (1 to 5 January 2027).
- One form of technical verification: public or judge-shared repo, recorded walkthrough, hosted demo, or a build explanation the sponsor can check against API usage records.

## The consent problem, read properly
The rules hand video sent through the API to Sign-Speak's customer EULA (revised 9 April 2024), which grants a perpetual, irrevocable, royalty-free licence including AI training, and requires the uploader to warrant every right and consent. Analysis and citations: https://www.novaracg.com/2026/12/15/you-keep-the-app-who-keeps-the-video-reading-the-fine-print-on-sign-speaks-iris-5-hackathon/

What that means for this entry:
1. Do not film Mo, and do not recruit Deaf testers casually. Their faces would enter a perpetual training licence on our word alone.
2. Test the pipeline with Sign-Speak's own text-to-avatar signing, which involves no person's face or identity. Label it as an avatar clip everywhere.
3. If we later use a real signer, the consent screen has to state, in plain language, that the clip goes to Sign-Speak, may be retained in backups, and is licensed for model training, and the person has to be able to decline. Our review page already blocks upload without an explicit consent confirmation; that copy needs to say this.

## What this means for the build
- 30% impact: the desk scenario (library, clinic front desk, school office) is real and unglamorous. The winning angle is not "translate anything"; it is "nothing leaves the desk as a fact until the signer confirms it", which protects Deaf people from being misquoted by a machine.
- 25% technical: real upload, real iris.5.glance call, deletion of the uploaded file afterwards, honest failure states, no silent retries on POST.
- 20% innovation: the review gate as the product. Most entries will be raw translators.
- 15% accessibility: keyboard reachable controls, visible focus, large touch targets, plain language, works at 320px, no reliance on colour alone.
- 10% demo: show the problem, the consent step, the draft, the correction, the confirmed text.

## Open questions to settle before the entry
- Judge trial route: a hosted page that runs without a key, or a recorded walkthrough plus repo. Decide after the live run.
- Whether to publish the repo publicly (not required).
- Submission target: a few days before 31 December 23:59 ET, per Mo's standing rule.
