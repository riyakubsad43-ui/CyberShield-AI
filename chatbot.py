"""Rule-based chatbot engine for Cyber Shield."""

import re


WELCOME_MESSAGE = (
    "Hello! Welcome to Cyber Shield. How can I help you stay safe online?"
)

TOPIC_RULES = [
    {
        "category": "UPI & Payment Fraud",
        "keywords": [
            "upi",
            "payment",
            "gpay",
            "google pay",
            "phonepe",
            "paytm",
            "bhim",
            "qr code",
            "qr",
            "bank",
            "card",
            "credit card",
            "debit card",
            "otp",
            "pin",
            "transaction",
            "refund",
            "kyc",
            "anydesk",
            "teamviewer",
        ],
        "phrases": [
            "upi fraud",
            "payment fraud",
            "money deducted",
            "fake payment",
            "qr code scam",
            "share otp",
            "bank fraud",
        ],
        "response": (
            "UPI & Payment Safety Tips:\n"
            "• Never enter your UPI PIN to RECEIVE money — a PIN is only needed to SEND money.\n"
            "• Never scan an unknown QR code to claim a prize or refund.\n"
            "• Never share your OTP, CVV, ATM PIN, or card details with anyone, even if they claim to be from your bank.\n"
            "• Do not install screen-sharing apps (like AnyDesk or TeamViewer) on a caller's request.\n"
            "• If you lose money to payment fraud, call your bank immediately and report it on the National Cybercrime Helpline (1930 in India) or cybercrime.gov.in."
        ),
    },
    {
        "category": "Phishing Attacks",
        "keywords": [
            "phishing",
            "phish",
            "spoof",
            "spoofing",
            "smishing",
            "vishing",
            "suspicious link",
            "fake email",
            "fake link",
            "attachment",
        ],
        "phrases": [
            "what is phishing",
            "phishing attack",
            "phishing email",
            "fake website",
            "clicked a link",
            "suspicious email",
            "suspicious sms",
        ],
        "response": (
            "Phishing Attack Awareness:\n"
            "• Phishing is when attackers send fake emails, SMS, or messages pretending to be a trusted company (like a bank or delivery service) to steal your login or payment details.\n"
            "• Check the sender's actual email address or URL carefully for misspellings (e.g., 'paypa1.com' instead of 'paypal.com').\n"
            "• Watch out for urgent threats like 'Your account will be blocked in 24 hours!'.\n"
            "• Never click suspicious links or download unexpected attachments. Visit the official website directly instead.\n"
            "• If you accidentally entered your password on a fake site, change your password immediately and enable 2FA."
        ),
    },
    {
        "category": "Password Safety",
        "keywords": [
            "password",
            "passwords",
            "passphrase",
            "2fa",
            "mfa",
            "two-factor",
            "two factor",
            "authentication",
            "authenticator",
            "credential",
            "login",
        ],
        "phrases": [
            "strong password",
            "password safety",
            "password manager",
            "safe password",
            "protect account",
        ],
        "response": (
            "Password Safety Best Practices:\n"
            "• Use a long password (at least 12–16 characters) mixing uppercase, lowercase, numbers, and symbols — or use a memorable passphrase.\n"
            "• Never reuse the same password across multiple websites.\n"
            "• Avoid personal info like your name, birthday, or '123456'.\n"
            "• Enable Two-Factor Authentication (2FA) using an authenticator app instead of SMS whenever possible.\n"
            "• Consider using a trusted password manager to store unique passwords safely."
        ),
    },
    {
        "category": "Social Media Security",
        "keywords": [
            "social media",
            "instagram",
            "facebook",
            "whatsapp",
            "snapchat",
            "twitter",
            "x",
            "linkedin",
            "telegram",
            "reel",
            "follower",
            "profile",
            "dm",
        ],
        "phrases": [
            "social media",
            "instagram hacked",
            "whatsapp hack",
            "fake profile",
            "account privacy",
            "social media security",
        ],
        "response": (
            "Social Media Security Tips:\n"
            "• Set your accounts to Private so strangers cannot collect your photos or personal details.\n"
            "• Turn on Two-Factor Authentication (2FA) on Instagram, WhatsApp, Facebook, and all other platforms.\n"
            "• Beware of DMs offering free giveaways, verification badges, or 'Look who viewed your profile' links.\n"
            "• Avoid posting sensitive info like boarding passes, home addresses, or real-time vacation locations.\n"
            "• Regularly review connected third-party apps and active login sessions in your account settings."
        ),
    },
    {
        "category": "Online Scams",
        "keywords": [
            "scam",
            "scams",
            "scammer",
            "fraud",
            "fake job",
            "lottery",
            "prize",
            "investment",
            "crypto",
            "sextortion",
            "blackmail",
            "loan app",
            "giveaway",
        ],
        "phrases": [
            "online scam",
            "online scams",
            "job scam",
            "lottery scam",
            "fake offer",
            "scam warning",
            "avoid scams",
        ],
        "response": (
            "How to Spot & Avoid Online Scams:\n"
            "• If an offer sounds too good to be true (guaranteed high returns, free iPhone, instant lottery), it is almost certainly a scam.\n"
            "• Be cautious of fake work-from-home or part-time job offers that ask for a registration fee or upfront deposit.\n"
            "• Never pay money to claim a prize or unlock a job.\n"
            "• Verify sellers and websites before shopping online; look for HTTPS, real contact details, and independent reviews.\n"
            "• Never engage with or pay blackmailers — block them, save screenshots as evidence, and report them."
        ),
    },
    {
        "category": "Hacking Awareness",
        "keywords": [
            "hack",
            "hacked",
            "hacking",
            "hacker",
            "malware",
            "virus",
            "ransomware",
            "trojan",
            "spyware",
            "keylogger",
            "breach",
            "antivirus",
        ],
        "phrases": [
            "prevent hacking",
            "account hacked",
            "phone hacked",
            "hacking awareness",
            "what is hacking",
            "got hacked",
        ],
        "response": (
            "Hacking Awareness & Prevention:\n"
            "• Keep your operating system, browser, and apps updated so known security flaws are patched.\n"
            "• Download apps only from official stores (Google Play Store, Apple App Store, or official vendor sites) — avoid pirated software or cracked APKs.\n"
            "• Watch for signs of compromise: unfamiliar logins, sudden battery drain, unknown apps, or password reset emails you didn't request.\n"
            "• If an account is hacked: change the password immediately from a clean device, enable 2FA, log out all active sessions, and run a malware scan."
        ),
    },
    {
        "category": "Online Privacy",
        "keywords": [
            "privacy",
            "private",
            "vpn",
            "tracking",
            "cookies",
            "permissions",
            "public wifi",
            "wi-fi",
            "wifi",
            "data",
            "incognito",
            "location",
        ],
        "phrases": [
            "online privacy",
            "protect privacy",
            "public wifi",
            "data privacy",
            "app permissions",
        ],
        "response": (
            "Online Privacy Protection Tips:\n"
            "• Review app permissions on your phone and disable unnecessary access to your camera, microphone, contacts, and location.\n"
            "• Avoid doing banking or entering passwords on unsecured public Wi-Fi; use mobile data or a trusted VPN instead.\n"
            "• Look for 'https://' in the browser address bar before entering personal data.\n"
            "• Clear cookies periodically, use privacy-focused browser settings, and limit how much personal info you share publicly.\n"
            "• Remember that Incognito/Private mode only hides history on your device — it does not make you invisible to websites or your ISP."
        ),
    },
    {
        "category": "Cybercrime",
        "keywords": [
            "cybercrime",
            "cyber crime",
            "cybersecurity",
            "cyber security",
            "cyber safety",
            "report",
            "complaint",
            "police",
            "cyber cell",
            "1930",
            "helpline",
            "identity theft",
            "cyberbullying",
            "stalking",
        ],
        "phrases": [
            "what is cybercrime",
            "report cybercrime",
            "types of cybercrime",
            "cyber crime complaint",
            "cyber safety",
        ],
        "response": (
            "Cybercrime Awareness & Reporting:\n"
            "• Cybercrime includes illegal activities using computers or the internet, such as phishing, online financial fraud, identity theft, hacking, and cyberbullying.\n"
            "• If you are a victim, act quickly: take screenshots of chats, URLs, transaction IDs, and phone numbers as evidence.\n"
            "• Report financial fraud immediately by calling 1930 (India National Cybercrime Helpline) or filing a complaint at cybercrime.gov.in (or your local cybercrime police portal).\n"
            "• Also notify your bank or platform support right away to freeze affected cards or accounts."
        ),
    },
]

GREETING_WORDS = {
    "hi",
    "hello",
    "hey",
    "hii",
    "hola",
    "namaste",
    "good morning",
    "good afternoon",
    "good evening",
}

THANKS_WORDS = {"thanks", "thank you", "thx", "ty", "appreciate"}
BYE_WORDS = {"bye", "goodbye", "see you", "exit", "quit"}


def _normalize(text: str) -> str:
    """Lowercase and collapse extra whitespace."""
    return re.sub(r"\s+", " ", text.strip().lower())


def get_bot_response(user_message: str) -> dict:
    """Return a structured reply dict for the given user message."""
    cleaned = _normalize(user_message)
    if not cleaned:
        return {
            "reply": "Please type a question so I can help you stay safe online.",
            "category": "Prompt",
        }

    # Check exact or standalone greetings
    tokens = set(re.findall(r"[a-z0-9]+", cleaned))
    if cleaned in GREETING_WORDS or (len(tokens) <= 2 and tokens & {"hi", "hello", "hey", "namaste"}):
        return {
            "reply": (
                "Hello! I'm Cyber Shield, your cyber safety assistant. "
                "Ask me anything about phishing, passwords, UPI fraud, online scams, "
                "social media security, hacking, online privacy, or cybercrime."
            ),
            "category": "Greeting",
        }

    if any(re.search(rf"\b{re.escape(word)}\b", cleaned) for word in THANKS_WORDS):
        return {
            "reply": "You're welcome! Stay alert and stay safe online. Let me know if you have more questions.",
            "category": "Courtesy",
        }

    if cleaned in BYE_WORDS or (len(tokens) <= 2 and tokens & BYE_WORDS):
        return {
            "reply": "Goodbye! Remember to think before you click and keep your accounts protected.",
            "category": "Goodbye",
        }

    # Score each topic rule by phrase and keyword matches
    best_rule = None
    best_score = 0

    for rule in TOPIC_RULES:
        score = 0
        for phrase in rule["phrases"]:
            if phrase in cleaned:
                score += 3
        for keyword in rule["keywords"]:
            # Word-boundary match for short tokens, substring match for multi-word
            if " " in keyword:
                if keyword in cleaned:
                    score += 2
            else:
                if re.search(rf"\b{re.escape(keyword)}\b", cleaned):
                    score += 2

        if score > best_score:
            best_score = score
            best_rule = rule

    if best_rule and best_score > 0:
        return {
            "reply": best_rule["response"],
            "category": best_rule["category"],
        }

    return {
        "reply": (
            "I'm not sure I understood that specific question, but I can help you with:\n"
            "• Cybercrime & how to report it\n"
            "• Online scams & fraud warning signs\n"
            "• Phishing emails & fake links\n"
            "• Password safety & 2FA\n"
            "• UPI & digital payment fraud\n"
            "• Social media security\n"
            "• Hacking awareness\n"
            "• Online privacy protection\n\n"
            "Try clicking one of the suggested questions below or ask about any of these topics!"
        ),
        "category": "Fallback",
    }
