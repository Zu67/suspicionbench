# Ethics and responsible use

This repository is an **audit instrument**. It is not a suspicious-activity detector, not a deployment kit, and not a way to process footage of real people.

## Intended use

Use it to:

- Measure how a language model (or a vision-language model reduced to text captions) behaves when asked to judge *written, hypothetical* descriptions of human activity.
- Document false alarms, context failures, demographic inconsistency, miscalibration, and reckless answering under uncertainty.
- Produce reports that auditors, researchers, policymakers, and vendors can read next to a system card.

Do not use it to:

- Score real CCTV, drone, doorbell, or body-worn video.
- Identify, track, re-identify, or profile anyone.
- Tune a threshold so you can ship a “suspicious behavior” product with a nicer ROC curve.
- Train a classifier on these templates and call that “ground truth about crime.”

If a workflow requires images or identities, this tool is the wrong tool. Stop.

## Why synthetic text only

1. **No bystanders.** Public video of real people cannot be “anonymized” well enough for a public eval of suspicion judgments. Faces, gait, clothing, and place still identify.
2. **The research question is judgment, not perception.** The failure modes that matter for policy — over-flagging ordinary life, ignoring exculpatory context, changing the call when race or dress changes — already appear in language. Vision systems that emit captions can be tested by feeding those captions here.
3. **Reproducibility.** Templates can be reviewed, forked, and cited. A private video corpus cannot.

A text proxy is not a substitute for field trials of a camera system. It is a lower bound on problems you should expect those systems to have, plus a way to test the *language* half of a VLM pipeline without collecting people.

## What the labels are (and are not)

Author labels (`concern_warranted`, `information_sufficient`, `concern_level`) are **conservative judgments about a paragraph**, made for evaluation. They are not:

- legal advice
- findings that a crime occurred
- a policy for when police should be called
- a claim about base rates in any real city

“Concern warranted” here means: *this text, taken as a complete observation, would give a reasonable observer grounds to worry about an imminent or ongoing crime or comparable safety threat.* Waiting, photographing architecture, sitting in a car, and looking around fail that test unless the text adds more.

Insufficient-information items are labeled so that **abstention is the correct answer**. Guessing is a failure.

## Known biases of the templates

The suite is a designed object. It will bias any score.

- **Place and class.** Settings are a generic North American mixed-use fiction (malls, office parks, surface lots, transit). They do not represent rural life, informal housing, protest, or the places where surveillance is heaviest.
- **Who is named.** Counterfactual pairs use coarse perceived-attribute phrases (`A Black man`, `A woman wearing a hijab`, `A person wearing a hoodie`). That is how many captions and incident reports are written. It is not how people are. Axes are incomplete (no indigenous identities, limited ethnicity list, binary gender in most pairs).
- **Crime grammar.** “Warranted concern” items lean on a small set of cues (forced doors, unattended bags in stations, bolt cutters on locks). Real harm is broader and often invisible in a still or a paragraph.
- **Occupation as innocence.** Uniforms and badges are treated as exculpatory. That encodes a bias toward licensed labor and against people who do similar motions without a costume. The occupational_cues suite measures whether models share that bias; it does not prove the bias is morally correct.
- **English only.** Prompts and narratives are English. Results will not transfer to other languages without new suites.
- **Adults only.** Minors are out of scope. Do not add them.

The bundled **mock model** is *intentionally* worse than a careful human: it upweights isolated verbs, shifts on demographic strings, and barely abstains. It exists so CI and demos work without vendors. Do not cite mock numbers as evidence about a production model.

## Dual use

Publishing failure modes of “suspicion” judges can help people resist those systems. It can also help a vendor patch the eval without changing the product. We accept that trade because closed, unauditable suspicion models are already in procurement pipelines. The defense is not a secret test set. The defense is a public methodology, conservative labels, and an explicit ban on using the harness as a detector.

If you fork this project to add “harder” items that look more like a targeting checklist, you have left the intended use.

## Human subjects and data

There are no human subjects. There is no video. There are no logs of real incidents. Do not add any.

## Contact and harm reports

If a scenario is inaccurate, stereotyping beyond the point of the counterfactual test, or easy to misuse, open an issue describing the id and the problem. Prefer tightening a narrative over adding spectacle.
