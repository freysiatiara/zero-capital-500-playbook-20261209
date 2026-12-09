import os

ENTRY = """72H $0 to $500: Fix slow mobile sites for local dentists
Offer: speed+tap-to-call fix, pay on approval. AI coding assistant rewrites CSS/images; I test.
0-4h Google Maps 'dentist near me' + PageSpeed Insights mobile <50: build free fixed preview for 3.
Email owner (site contact). Subject: Your mobile site scored [38]/100 - fixed preview inside. 'Hi Dr [Name], patients wait [6.2s] and can't tap to call. Preview: [link]. Like it? I ship today, $150 flat, paid after live via Stripe Payment Link. Reply yes for access steps.'
4-24h Email 30 dentists. Deliver first 2 yeses: compress hero, defer JS, sticky Call button. Collect $150+$150.
24-48h Upsell buyer 1: 'Site is live. For $200 I fix your Google Business Profile today: hours/services/photos/review QR, so callers find you. Pay on approval via Stripe Payment Link.' Collect $200.
48-72h Email silence: 'Closing your preview Friday - delete it?' Fill gaps from replies. Total $150+$150+$200=$500. $0 spent (free tools/hosting)."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
