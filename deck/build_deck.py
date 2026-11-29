"""Build the Sunwai pitch deck PDF (text-first: the hackathon reads the text)."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether,
)

GREEN = colors.HexColor("#0d3b2e")
AMBER = colors.HexColor("#e8a33d")
INK = colors.HexColor("#14261f")
MUTED = colors.HexColor("#5c6b64")
CREAM = colors.HexColor("#fbf7ef")

H1 = ParagraphStyle("H1", fontName="Helvetica-Bold", fontSize=22, leading=26,
                    textColor=GREEN, spaceAfter=10)
KICKER = ParagraphStyle("KICKER", fontName="Helvetica-Bold", fontSize=9, leading=12,
                        textColor=AMBER, spaceAfter=6)
H2 = ParagraphStyle("H2", fontName="Helvetica-Bold", fontSize=12.5, leading=16,
                    textColor=GREEN, spaceBefore=10, spaceAfter=4)
BODY = ParagraphStyle("BODY", fontName="Helvetica", fontSize=10.5, leading=15,
                      textColor=INK, spaceAfter=7)
SMALL = ParagraphStyle("SMALL", fontName="Helvetica", fontSize=9, leading=12.5,
                       textColor=MUTED, spaceAfter=5)
BULLET = ParagraphStyle("BULLET", parent=BODY, leftIndent=12, bulletIndent=2,
                        spaceAfter=4)
QUOTE = ParagraphStyle("QUOTE", fontName="Helvetica-Oblique", fontSize=11.5, leading=17,
                       textColor=GREEN, leftIndent=10, spaceBefore=4, spaceAfter=10)
TITLE = ParagraphStyle("TITLE", fontName="Helvetica-Bold", fontSize=34, leading=38,
                       textColor=GREEN, spaceAfter=8)
SUB = ParagraphStyle("SUB", fontName="Helvetica", fontSize=13.5, leading=19,
                     textColor=INK, spaceAfter=14)


def bullets(items):
    return [Paragraph(t, BULLET, bulletText="-") for t in items]


def kv_table(rows, widths):
    data = [[Paragraph(f"<b>{a}</b>", SMALL), Paragraph(b, SMALL)] for a, b in rows]
    t = Table(data, colWidths=widths, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#dcd3c2")),
    ]))
    return t


story = []

# 1. Cover
story += [
    Spacer(1, 40 * mm),
    Paragraph("SUNWAI &nbsp;·&nbsp; sunwai, \u201cto be heard\u201d &nbsp;·&nbsp; India Runs on Voice", KICKER),
    Paragraph("Speak for 60 seconds.<br/>Walk out with a filed complaint.", TITLE),
    Spacer(1, 6 * mm),
    Paragraph(
        "A voice-first document engine for the Indian workers who can speak but cannot write the "
        "paperwork India runs on. Built for <b>India Runs on Voice</b> (Scaler × Wispr Flow), "
        "track 01 — Civic services.", SUB),
    Spacer(1, 10 * mm),
    kv_table([
        ("Live prototype", "https://sunwai-speak-and-file-rryly1-preview.freebuff.site"),
        ("Code", "public GitHub repository, starts with <code>docker compose up</code>, no keys"),
        ("Track", "01 — Public infrastructure and civic services"),
        ("First vertical", "unpaid wages to Labour-cum-Conciliation Officer (Code on Wages, 2019)"),
        ("Submitter", "Syed Muneebuddin"),
    ], [34 * mm, 130 * mm]),
    PageBreak(),
]

# 2. The 60-second version
story += [
    Paragraph("THE SIXTY-SECOND VERSION", KICKER),
    Paragraph("What this is, in one paragraph", H1),
    Paragraph(
        "Hundreds of millions of Indians lose wages, get refused refunds or are cheated by a scheme, "
        "and never file — not because they lack the facts, but because filing demands written English "
        "and knowledge of which office has jurisdiction. Sunwai takes 60 seconds of speech in Hindi or "
        "Hinglish, extracts the facts, asks the person to confirm them by voice, decides which Indian "
        "forum actually has authority, drafts the complaint in the format that office accepts, and then "
        "<b>reads the finished document and the office's reply back aloud</b> in the same language.", BODY),
    Paragraph(
        "It is not a grievance portal and not a chatbot. It is the missing layer between a spoken "
        "grievance and a paper an office must acknowledge.", BODY),
    Paragraph("Why this and not the obvious version", H2),
    *bullets([
        "The brief's own civic example is \u201cvoice-based grievance filing\u201d. Transcription is the easy half "
        "and every team will do it. The hard half is <b>jurisdiction and format</b>: which office, in what "
        "layout, with which annexures, before which date.",
        "A complaint typed into the wrong forum is worse than no complaint — it burns the person's one "
        "day off and teaches him the system does not work.",
        "Reading the <b>reply</b> back is the part nobody builds, and it is the part that keeps him going "
        "after filing.",
    ]),
    PageBreak(),
]

# 3. Problem, concrete
story += [
    Paragraph("PROBLEM", KICKER),
    Paragraph("Ramesh, 44, Gurugram", H1),
    Paragraph(
        "A security guard from Chhapra, eleven years in the city. His contractor owes him <b>Rs 18,000</b> "
        "for two months. He speaks Hindi and Bhojpuri fluently.", BODY),
    Paragraph("What he has", H2),
    *bullets([
        "The facts, exactly right — dates, amount, site, supervisor's name.",
        "Evidence: an attendance register photo, WhatsApp messages, a contractor's number.",
        "A phone, a data pack, and the willingness to spend a day at an office.",
    ]),
    Paragraph("What he does not have", H2),
    *bullets([
        "Written English. The complaint form is in English.",
        "The knowledge that his forum is the <b>Labour-cum-Conciliation Officer</b>, not the police station, "
        "not the municipal office, not the labour court.",
        "Anyone who will read the reply to him when it comes.",
    ]),
    Paragraph("So he pays an agent Rs 500–5,000, or he gives up.", QUOTE),
    Paragraph(
        "Multiply him by the domestic worker, the gig rider, the tailor, the construction helper, the small "
        "farmer denied a claim. This is the same person in a different shirt.", BODY),
    PageBreak(),
]

# 4. Why voice
story += [
    Paragraph("WHY VOICE IS THE ONLY DOOR", KICKER),
    Paragraph("Every other interface loses him at screen one", H1),
    *bullets([
        "<b>He cannot type English.</b> The hackathon brief's own figure: 89 of 100 Indians do not speak "
        "English. A form-first product asks him to produce, in a second language, the one thing he came for help with.",
        "<b>India speaks 22 scheduled languages</b> and hundreds of dialects; the paperwork speaks one. Voice is the "
        "only input that meets people in the language they think in.",
        "<b>His evidence is spoken.</b> \u201cGanesh contractor, site 4, do mahine se paisa nahi diya\u201d is a complete, "
        "accurate statement of a legal claim. It contains employer, period and default. It is unusable only "
        "because no one has written it down in the right shape.",
        "<b>The output must be audio too.</b> A document he cannot read is a document he cannot check. If he cannot "
        "verify what was filed in his name, he will not trust it — and he should not.",
    ]),
    Paragraph("The design consequence", H2),
    Paragraph(
        "Voice in, paper out, voice back: speak to confirm, confirm to generate, then hear the draft and the office's "
        "reply read aloud in the same language. No screen in this loop requires reading English.", BODY),
    PageBreak(),
]

# 5. Solution flow
story += [
    Paragraph("SOLUTION", KICKER),
    Paragraph("One core flow, working end to end", H1),
    kv_table([
        ("1. Bolo", "One large mic button. Up to 90 seconds of Hindi/Hinglish, live transcript with interim "
                    "results so the speaker sees words appear as he talks. Mic dead? A typed fallback with a "
                    "sample complaint preloaded, so the demo never dies."),
        ("2. Confirm", "Employer, amount, months unpaid, work type, district extracted by rule, shown as large "
                       "editable fields, and asked back aloud: \u201cAapka employer Ganesh hai, aur 18,000 rupaye "
                       "baaki hai — sahi hai?\u201d No unconfirmed fact ever reaches the document."),
        ("3. File", "The rule table picks the forum with real jurisdiction and the limitation/follow-up date. The "
                    "document is generated in the layout a labour office accepts: To, subject, numbered facts, "
                    "legal ground, prayer, declaration, annexures."),
        ("4. Suno", "\u201cSun kar dekhein\u201d reads the whole draft aloud in Hindi, then the office's reply the same way, "
                    "with the next action in three spoken lines."),
        ("5. Take away", "Print/PDF, a WhatsApp-ready copy, and a follow-up card: \u201c30 din baad yeh office jaana hai\u201d."),
    ], [26 * mm, 138 * mm]),
    Paragraph(
        "The engine refuses to invent a section number, an address or a date. Where it does not know, it leaves a "
        "blank for the counter — a wrong legal citation is how you lose a case before it starts.", SMALL),
    PageBreak(),
]

# 6. What is new
story += [
    Paragraph("WHAT IS ACTUALLY NEW", KICKER),
    Paragraph("The forum-and-format library, not the transcription", H1),
    Paragraph(
        "Speech-to-text is a commodity and will be a browser default within a year. The defensible asset is a "
        "structured, per-language library of <b>Indian grievance to forum to accepted format to annexure list to "
        "limitation date</b>, and a legibility layer that turns both directions of the correspondence into speech.", BODY),
    kv_table([
        ("Jurisdiction graph", "Grievance type to the office that can actually act, with the statutory basis. Unpaid "
                               "wages to Labour-cum-Conciliation Officer (Code on Wages, 2019). Defective goods to "
                               "District Consumer Commission. Bank fraud to RBI Ombudsman. Information to the named "
                               "public authority. Cyber fraud to 1930 and the local cyber cell."),
        ("Format templates", "The layout each office accepts, per document type — not a generic letter."),
        ("Annexure engine", "The evidence checklist for that forum, stated in words the person recognises "
                            "(\u201cregister ki photo\u201d, \u201cWhatsApp message\u201d)."),
        ("Legibility layer", "Draft read aloud before filing; reply read aloud after. The only part of the loop that "
                             "makes the case survivable."),
        ("Language posture", "Hinglish-first, not translation-first: the complaint is drafted in English legalese "
                             "but confirmed and read back in Hindi, which is how the person actually thinks."),
    ], [32 * mm, 132 * mm]),
    Paragraph(
        "That library is also the moat: it is expensive to build, it compounds with every vertical, and it is "
        "worthless to a competitor who only ships a transcriber.", BODY),
    PageBreak(),
]

# 7. Built today
story += [
    Paragraph("WHAT EXISTS TODAY", KICKER),
    Paragraph("A working prototype, not a mockup", H1),
    *bullets([
        "The full loop works in a browser: voice or typed input to confirmation to generated complaint to Hindi "
        "read-back to print, WhatsApp copy, follow-up date.",
        "Runs with <b>docker compose up</b> on nginx:alpine, one HTML file, <b>no API keys, no .env</b>. The main "
        "screen renders with zero configuration.",
        "No analytics, no third-party scripts, no server-side storage of anyone's data. Strict CSP.",
        "Live link mirrors the repo exactly: https://sunwai-speak-and-file-rryly1-preview.freebuff.site",
    ]),
    Paragraph("How the stack was chosen", H2),
    kv_table([
        ("Speech in", "Browser SpeechRecognition, hi-IN, continuous + interim results. Free, keyless, audio not stored."),
        ("Speech out", "Browser speechSynthesis. The read-back is the product, not a feature."),
        ("Extraction", "Deterministic rules — explainable and testable, and it cannot hallucinate an amount."),
        ("Serving", "nginx:alpine. No database to fail, no service to pay for."),
    ], [26 * mm, 138 * mm]),
    Paragraph("Scope discipline", H2),
    Paragraph(
        "Round 2 asked for one core flow that works, not a full product. Breadth is deliberately deferred: "
        "a half-working five-vertical app demonstrates less than one loop that survives a real complaint.", BODY),
    PageBreak(),
]

# 8. Users & market
story += [
    Paragraph("USERS AND MARKET", KICKER),
    Paragraph("Who is on the other side of this", H1),
    Paragraph("Primary user", H2),
    Paragraph(
        "The informal worker with a documented grievance and no written English: security guards, construction "
        "labour, domestic workers, gig delivery riders, tailors, small farmers. Roughly <b>90% of India's "
        "workforce is informal</b> — the segment is not a niche, it is the majority of working India.", BODY),
    Paragraph("Second user, same engine", H2),
    Paragraph(
        "The helper who files on their behalf — a legal aid volunteer, a union rep, a CSC operator, a labour "
        "department clerk. They are literate but time-poor, and they file dozens of these. They are the "
        "distribution, not a compromise.", BODY),
    Paragraph("How big the first wedge is", H2),
    *bullets([
        "Wage-default cases are the highest-frequency, lowest-ambiguity civil grievance in the country, and the "
        "one where a correctly addressed paper changes the outcome fastest.",
        "Adjacent verticals reuse the same pipeline with a different forum rule and a different template: "
        "consumer complaints, RTI, bank ombudsman, cyber fraud.",
        "Revenue paths, in order of realism: CSR-funded legal aid programmes, NGO and union licences per "
        "counter, government department deployments, and eventually a per-filing fee paid by the institution, "
        "never by the worker.",
    ]),
    Paragraph("Estimates above are reasoned, not measured. Any number in this deck that is not attributed is ours "
              "and should be treated as a hypothesis to test in the pilot.", SMALL),
    PageBreak(),
]

# 9. Dependencies
story += [
    Paragraph("DEPENDENCIES", KICKER),
    Paragraph("What this leans on, what it costs, and what happens when it breaks", H1),
    kv_table([
        ("Browser Web Speech API<br/>(speech in)",
         "Free, no key, built into Chrome/Edge. <b>Risk:</b> cloud-backed, so accuracy depends on the network and the "
         "accent; absent in Firefox. <b>Fallback:</b> typed input with a preloaded sample, so the product is never "
         "dead. <b>Upgrade path:</b> a server-side STT key (env var already scaffolded) for Firefox and offline sites."),
        ("Browser speechSynthesis<br/>(speech out)",
         "Free, offline, per-device voices. <b>Risk:</b> voice quality varies by Android device. <b>Fallback:</b> "
         "the text stays on screen; nothing depends on the voice being pretty."),
        ("Optional LLM<br/>(extraction, read-back summary)",
         "<b>Not required today</b> — extraction is rule-based. If enabled, cost is roughly a few paise per "
         "complaint, not per minute. <b>Risk:</b> provider price changes and rate limits. <b>Fallback:</b> rules "
         "stay the default path; the LLM only improves messy phrasing."),
        ("Hosting",
         "A single static file — free-tier static hosting is sufficient. <b>Risk:</b> none material; no database, "
         "no queue, no background worker."),
        ("Legal content<br/>(the real dependency)",
         "Forum rules and limitation periods change. <b>Mitigation:</b> content is a versioned table with a date "
         "stamp per entry, reviewed against the statute, and the output is stamped a <b>draft to be verified at "
         "the office</b>. We never present it as legal advice."),
    ], [34 * mm, 130 * mm]),
    PageBreak(),
]

# 10. GTM
story += [
    Paragraph("GO TO MARKET", KICKER),
    Paragraph("Do not ask one worker at a time to install an app", H1),
    Paragraph(
        "Consumer distribution for this user is a trap: the person needs this product once or twice in a decade, "
        "so app-install CAC can never be recovered. The case must walk in by itself.", BODY),
    kv_table([
        ("Channel 1 —<br/>counters",
         "A tablet at a legal aid clinic, labour union office, CSC centre or district labour office. The worker "
         "walks in with the grievance; the operator runs Sunwai in front of him. One device serves hundreds of "
         "cases, and the operator is the one who gets trained, not the worker."),
        ("Channel 2 —<br/>WhatsApp",
         "Filing is a link, not an install: the drafted complaint and the follow-up date arrive as a WhatsApp "
         "message he already knows how to open and forward."),
        ("Channel 3 —<br/>the offices themselves",
         "Labour departments and municipal bodies have a backlog of badly-addressed complaints. A correctly "
         "formatted intake saves them triage time; that is the argument for a departmental pilot, and the "
         "argument for who pays."),
    ], [30 * mm, 134 * mm]),
    Paragraph("First 90 days after this hackathon", H2),
    *bullets([
        "Weeks 1–2: pilot at one legal aid clinic in Delhi NCR and one union in Gurugram; 25 real wage complaints.",
        "Weeks 3–6: add the consumer-commission and RTI verticals on the same engine; instrument the five metrics.",
        "Weeks 7–12: publish the filing-completion and follow-through numbers, then approach one district labour "
        "office and one CSR-funded legal aid programme with evidence instead of a deck.",
    ]),
    PageBreak(),
]

# 11. Metrics
story += [
    Paragraph("HOW WE WILL KNOW IT WORKS", KICKER),
    Paragraph("Five numbers, with targets", H1),
    kv_table([
        ("1. Completion rate", "% of people who start speaking and reach a printable complaint. <b>Target 60%+.</b> "
                               "This is the honest test of whether voice-first actually removes the barrier."),
        ("2. Time to document", "Median, first tap to finished paper. <b>Target under 6 minutes</b>, against two or "
                                "three visits across a week today."),
        ("3. Cost per filing", "Server and speech cost per successful filing. <b>Target under Rs 1</b>, against "
                               "Rs 500–5,000 for the agent route."),
        ("4. Follow-through", "% who report actually visiting the office on the follow-up date. <b>Target 50%+.</b> "
                              "A filing nobody delivers is theatre."),
        ("5. Outcome", "% of filed complaints with a first hearing or written response within 45 days. "
                       "<b>This is the only number that matters</b>; the rest are leading indicators."),
    ], [34 * mm, 130 * mm]),
    Paragraph(
        "Each of these is measurable in the pilot with a paper log if necessary — no instrumentation fantasy.", SMALL),
    PageBreak(),
]

# 12. Risks
story += [
    Paragraph("RISKS", KICKER),
    Paragraph("Stated honestly, with what we do about each", H1),
    kv_table([
        ("Wrong forum or wrong fact<br/><i>(the real risk)</i>",
         "A refusal at the counter destroys trust permanently. <b>Mitigation:</b> nothing is generated from an "
         "unconfirmed fact; everything is read back before filing; the document is stamped a draft; the engine "
         "leaves blanks rather than invent citations."),
        ("Legal liability",
         "We are a drafting and legibility tool, not a lawyer. <b>Mitigation:</b> no advice, no outcome promises, "
         "explicit verification step, and a visible statement of what the tool does and does not do."),
        ("Speech recognition on real accents in real noise",
         "Construction sites and buses are not demo rooms. <b>Mitigation:</b> confirmation-by-voice is the "
         "accent-proofing mechanism; ask for one fact at a time, never the whole story again."),
        ("One-time-use product",
         "Low repeat usage per person. <b>Mitigation:</b> the counter model and WhatsApp delivery — the unit of "
         "distribution is an operator, not an individual."),
        ("Policy and content drift",
         "Forums and limitation periods change. <b>Mitigation:</b> versioned content table with date stamps and a "
         "review cadence; stale entries are flagged, not silently used."),
    ], [38 * mm, 126 * mm]),
    PageBreak(),
]

# 13. Roadmap + close
story += [
    Paragraph("WHAT COMES NEXT", KICKER),
    Paragraph("Round 3 and the twelve months after", H1),
    *bullets([
        "<b>Round 3:</b> the same core loop, hardened — real complaint intake at the pilot, three more verticals "
        "(consumer, RTI, bank ombudsman) on the same engine, and an operator mode for a tablet at a counter.",
        "<b>Then:</b> vernacular-first read-back in Bhojpuri, Marathi and Tamil; WhatsApp-native delivery; an "
        "office-side view so a clerk can see a correctly formatted intake instead of a handwritten page.",
        "<b>Never:</b> auto-filing without the person's spoken confirmation, or a document the person cannot hear "
        "before it goes out in their name.",
    ]),
    Paragraph("The one sentence to remember", H2),
    Paragraph(
        "Everyone can transcribe Hindi. Almost nobody has encoded which Indian office has jurisdiction over which "
        "grievance, in what format, with which annexures, before which date — and then made that legible to someone "
        "who cannot read. That library is the product. Voice is just the front door.", QUOTE),
    Spacer(1, 8 * mm),
    Paragraph("Links", H2),
    kv_table([
        ("Live prototype", "https://sunwai-speak-and-file-rryly1-preview.freebuff.site"),
        ("Repository", "public GitHub repo — <code>docker compose up</code>, port 8080, no keys required"),
        ("Demo video", "YouTube, under 3 minutes, showing one real wage complaint filed end to end"),
        ("Contact", "Syed Muneebuddin · muneeb0404@gmail.com"),
    ], [32 * mm, 132 * mm]),
]

doc = SimpleDocTemplate(
    "Sunwai-Pitch-Deck.pdf", pagesize=A4,
    leftMargin=22 * mm, rightMargin=22 * mm, topMargin=20 * mm, bottomMargin=18 * mm,
    title="Sunwai — speak for 60 seconds, walk out with a filed complaint",
    author="Syed Muneebuddin", subject="India Runs on Voice — Round 2 pitch deck",
)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(CREAM)
    canvas.rect(0, 0, A4[0], A4[1] * 0 + 0)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(22 * mm, 10 * mm, "Sunwai · India Runs on Voice · Civic services")
    canvas.drawRightString(A4[0] - 22 * mm, 10 * mm, "%d" % doc.page)
    canvas.restoreState()

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("built Sunwai-Pitch-Deck.pdf")
