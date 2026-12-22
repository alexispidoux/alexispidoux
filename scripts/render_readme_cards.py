
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
STATIC = os.getenv("STATIC") == "1"

CARDS.mkdir(exist_ok=True)


def render_hero():
    animations = "" if STATIC else """
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(12px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes drift {
        0%, 100% { transform: translateX(0); }
        50% { transform: translateX(-8px); }
    }

    @keyframes glow {
        0%, 100% { opacity: .25; }
        50% { opacity: .75; }
    }

    .content { animation: fadeIn 1.4s ease-out both; }
    .mountains { animation: drift 12s ease-in-out infinite; }
    .light { animation: glow 5s ease-in-out infinite; }

    @media (prefers-reduced-motion: reduce) {
        * { animation: none !important; }
    }
    """

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
        width="1200" height="420" viewBox="0 0 1200 420">

    <defs>
        <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#050D19"/>
            <stop offset="55%" stop-color="#0B1D33"/>
            <stop offset="100%" stop-color="#142F4B"/>
        </linearGradient>

        <linearGradient id="mountain" x1="0" y1="0" x2="0.8" y2="1">
            <stop offset="0%" stop-color="#A8D4FF" stop-opacity=".85"/>
            <stop offset="100%" stop-color="#315D86" stop-opacity=".12"/>
        </linearGradient>

        <linearGradient id="front" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#426D96"/>
            <stop offset="100%" stop-color="#102A45"/>
        </linearGradient>

        <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stop-color="#8DBBFF" stop-opacity="0"/>
            <stop offset="50%" stop-color="#8DBBFF" stop-opacity=".7"/>
            <stop offset="100%" stop-color="#8DBBFF" stop-opacity="0"/>
        </linearGradient>

        <radialGradient id="atmosphere">
            <stop offset="0%" stop-color="#7CB9F2" stop-opacity=".18"/>
            <stop offset="100%" stop-color="#7CB9F2" stop-opacity="0"/>
        </radialGradient>
    </defs>

    <style>{animations}</style>

    <rect width="1200" height="420" rx="18" fill="url(#background)"/>

    <circle cx="920" cy="170" r="290" fill="url(#atmosphere)"/>

    <!-- Fine technical grid -->
    <g stroke="#A8C9E8" opacity=".055" stroke-width="1">
        <path d="M600 0V420 M700 0V420 M800 0V420 M900 0V420 M1000 0V420 M1100 0V420"/>
        <path d="M600 80H1200 M600 160H1200 M600 240H1200 M600 320H1200"/>
    </g>

    <!-- Background mountain range -->
    <g class="mountains">
        <path d="M520 350 L690 190 L755 245 L850 110 L940 225 L1020 155 L1200 330 L1200 420 L520 420Z"
              fill="#244766" opacity=".55"/>

        <path d="M690 190 L755 245 L850 110 L940 225 L890 195 L850 110 L795 225Z"
              fill="url(#mountain)"/>

        <path d="M850 110 L875 159 L852 149 L835 163Z"
              fill="#E4F2FF" opacity=".75"/>

        <path d="M940 225 L1020 155 L1200 330 L1200 420 L900 420Z"
              fill="#183752" opacity=".8"/>

        <path d="M520 350 L690 190 L755 245 L850 110"
              fill="none" stroke="#9CCBFA" stroke-width="1.5" opacity=".35"/>
    </g>

    <!-- Foreground mountain -->
    <path d="M630 420 L810 260 L900 315 L1030 205 L1200 350 L1200 420Z"
          fill="url(#front)" opacity=".85"/>

    <path d="M810 260 L900 315 L1030 205 L1080 260"
          fill="none" stroke="#B8D9F8" stroke-width="1.3" opacity=".35"/>

    <!-- Small atmospheric detail -->
    <circle class="light" cx="850" cy="110" r="4" fill="#D9ECFF"/>

    <!-- Text -->
    <g class="content">
        <text x="72" y="72"
              fill="#8DBBFF"
              font-family="Arial, sans-serif"
              font-size="13"
              letter-spacing="4">
            ALEXIS PIDOUX
        </text>

        <path d="M72 92H390" stroke="url(#line)" stroke-width="1"/>

        <text x="68" y="174"
              fill="#F0F6FC"
              font-family="Arial, sans-serif"
              font-size="58"
              font-weight="600"
              letter-spacing="-2">
            Engineering
        </text>

        <text x="72" y="224"
              fill="#A9C9E8"
              font-family="Arial, sans-serif"
              font-size="26"
              font-weight="300">
            Beyond the ordinary.
        </text>

        <text x="74" y="285"
              fill="#A4B7CA"
              font-family="Arial, sans-serif"
              font-size="15"
              letter-spacing="1">
            SOFTWARE  /  AI  /  PRODUCT DEVELOPMENT
        </text>

        <text x="74" y="370"
              fill="#6686A6"
              font-family="Arial, sans-serif"
              font-size="11"
              letter-spacing="2">
            BUILDING · EXPLORING · LEARNING
        </text>
    </g>

    <!-- Coordinates -->
    <g fill="#91B6D8" font-family="Arial" font-size="10"
       letter-spacing="1.5" opacity=".8">
        <text x="1030" y="55">FRENCH ALPS</text>
        <text x="1030" y="72">45° N / 6° E</text>
        <text x="1070" y="390">ALT. 2,000 M</text>
    </g>

    <path d="M1020 82H1150" stroke="#8DBBFF" opacity=".35"/>
    <path d="M1140 380H1150V390" fill="none"
          stroke="#8DBBFF" opacity=".6"/>

    </svg>'''

    (CARDS / "hero.svg").write_text(svg, encoding="utf-8")
    print("Hero card generated.")


if __name__ == "__main__":
    render_hero()
    print("Done.")
