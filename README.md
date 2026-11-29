# Sunwai (सुनवाई) — speak for 60 seconds, walk out with a filed complaint

A voice-first web app for the workers who keep India running but cannot read the paperwork India runs on.

**Live prototype:** https://sunwai-speak-and-file-rryly1-preview.freebuff.site

Built for **India Runs on Voice** (Scaler × Wispr Flow), track 01 — Civic services.

---

## The problem

Ramesh is 44, a security guard in Gurugram from Chhapra. His contractor owes him Rs 18,000 for two months. He speaks Hindi and Bhojpuri fluently. He cannot write a formal complaint in English, he does not know that his forum is the **Labour-cum-Conciliation Officer**, and when a reply finally arrives he cannot read it. His evidence — an attendance register photo, WhatsApp messages, a supervisor's number — is real and completely unusable.

Today his options are to pay an agent Rs 500–5,000, or to give up. A form-first product loses him at screen one: every field assumes he can type English and already knows which office to approach. A voice-first product starts where he already is — talking.

## What Sunwai does

One core flow, end to end:

1. **Bolo** — he holds one button and explains it the way he would to a friend: *"Ganesh contractor, site 4, do mahine se paisa nahi diya, register ki photo hai."*
2. **Confirm** — Sunwai extracts employer, amount, months, work type and district, shows them as large editable fields, and asks back by voice. Nothing is generated from an unconfirmed fact.
3. **File** — it picks the forum that actually has jurisdiction, drafts the complaint in the format that office accepts (subject, numbered facts, legal ground, prayer, declaration, annexure checklist), and shows the limitation/follow-up date.
4. **Suno** — the whole document is read back aloud in Hindi, so the person who cannot read it can still check it, and the office's reply can be read aloud the same way.

He leaves with a printable PDF, a WhatsApp-ready version, and a follow-up date.

## What is built today (and what is not)

Built: the full loop above, in Hindi/Hinglish, for **unpaid wages** → Labour-cum-Conciliation Officer (Code on Wages, 2019). Live transcript with interim results, rule-based fact extraction, editable confirmation, generated document, print/PDF, WhatsApp copy, Hindi speech read-back, follow-up date. Typed fallback with a sample complaint so the demo works even with no microphone.

Not built yet (deliberately out of Round 2 scope): additional verticals (consumer commission, RTI, RBI Ombudsman, cyber fraud 1930), server-side speech recognition for browsers without it, accounts, and any storage of personal data.

## Run it

Requires Docker. No API keys, no `.env`, no build step.

On Windows, Docker Desktop needs the WSL2 backend: run `wsl --install` in an Administrator PowerShell and reboot once. Without it Docker Desktop installs but its engine never starts.

```bash
docker compose up
```

Open <http://localhost:8080>. The main screen appears with no configuration at all.

Without Docker, the app is one static file — open `index.html` in Chrome (voice input needs `localhost` or `https`; `file://` will show the typed fallback).

## Environment variables

None are required. See `.env.example` for the optional ones and what happens when they are absent (`key not set` → the built-in fallback is used). No real keys are committed.

## How it works

| Piece | Implementation | Why |
|---|---|---|
| Speech in | Browser `SpeechRecognition` / `webkitSpeechRecognition`, `lang="hi-IN"`, continuous + interim results | Zero cost, zero keys, no audio leaves the device |
| Speech out | Browser `speechSynthesis`, `hi-IN` | The read-back is the product, not a feature |
| Extraction | Rule-based: employer keywords (contractor / thekedar / malik / seth, before or after the name), rupee amounts, month counts, work type, district/state | Deterministic, explainable, no key, no hallucinated amounts |
| Forum selection | Explicit rule table per grievance type → office name + limitation date | A generic "authority" is useless at a counter |
| Document | Fixed Indian labour-office layout, confirmed facts only | Never invents a section number, address or date |
| Serving | nginx:alpine, one HTML file | Starts with no keys, cannot fail on a data layer that isn't there |

## Privacy

No analytics, no third-party scripts, no audio or transcript leaves the browser in this prototype. Nothing is stored server-side; the nginx config ships a strict CSP and `Referrer-Policy: no-referrer`.

## Honest limitations

- Speech recognition quality depends on the browser and the network (Chrome's recogniser is cloud-backed). Firefox has no `SpeechRecognition`, so it falls back to typed input.
- Extraction is rule-based, so unusual phrasing needs the confirmation step to correct it. That step is the design, not a patch.
- The generated document is a **draft**, stamped as such, to be verified at the labour office.
- Round 2 scope is one vertical. The engine is the reusable part.

## License

MIT — see `LICENSE`.
