# ============================================================
#  Vandy - AI Chatbot  🔥  v3.0
#  Gen-Z vibes. Cartoon UI. Orange & Black. No cap.
#
#  3-tier brain system (no API key needed to be smart!):
#   Tier 1 — Local math & science engine  (always works)
#   Tier 2 — Built-in knowledge base      (always works)
#   Tier 3 — Claude API boost             (optional, unlocks deeper convos)
# ============================================================

import streamlit as st
import time
import random
import re
import math
import operator

# ─────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────
st.set_page_config(
    page_title="Vandy 🔥 AI Chatbot",
    page_icon="🔥",
    layout="centered",
)

# ─────────────────────────────────────────
# CUSTOM CSS — orange/black cartoon style
# ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka+One&family=Nunito:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
    background-color: #0d0d0d;
    color: #f5f5f5;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { max-width: 780px; padding-top: 1.5rem; padding-bottom: 7rem; }

[data-testid="stAppViewContainer"] {
    background-image: radial-gradient(circle, #ff6b0014 1px, transparent 1px);
    background-size: 28px 28px;
    background-color: #0d0d0d;
}

/* ── Header ── */
.app-header { text-align: center; padding: 1rem 0 0.6rem; }
.app-header h1 {
    font-family: 'Fredoka One', cursive;
    font-size: 3rem; color: #ff6b00;
    text-shadow: 4px 4px 0px #000, -2px -2px 0px #000, 2px -2px 0px #000, -2px 2px 0px #000;
    letter-spacing: 1px; margin: 0;
    animation: wiggle 3s ease-in-out infinite;
}
@keyframes wiggle { 0%,100%{transform:rotate(-1deg)} 50%{transform:rotate(1.5deg)} }
.app-header .sub {
    font-size: 1rem; font-weight: 800; color: #ffaa00;
    letter-spacing: 0.05em; margin-top: 0.2rem; text-transform: uppercase;
}
.pill {
    display: inline-flex; align-items: center; gap: 6px;
    border-radius: 99px; padding: 0.25rem 1rem; font-size: 0.78rem;
    font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; margin-top: 0.5rem;
}
.pill-orange { background:#1a0a00; border:3px solid #ff6b00; color:#ff6b00; box-shadow:3px 3px 0 #ff6b00; }
.pill-purple { background:#0a001a; border:3px solid #7b2fff; color:#b56bff; box-shadow:3px 3px 0 #7b2fff; margin-left:0.4rem; }
.pill-green  { background:#001a0a; border:3px solid #22c55e; color:#4ade80; box-shadow:3px 3px 0 #22c55e; margin-left:0.4rem; }
.status-dot { width:8px; height:8px; border-radius:50%; animation:blink 1.5s infinite; }
.dot-orange { background:#ff6b00; }
.dot-green  { background:#22c55e; }
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.2} }
.divider { border:none; border-top:3px dashed #ff6b0040; margin:1rem 0; }

/* ── Mode banner ── */
.mode-banner {
    border-radius: 14px; padding: 0.55rem 1rem; margin: 0.6rem 0;
    font-size: 0.82rem; font-weight: 800; border: 3px solid;
    text-align: center; letter-spacing: 0.04em;
}
.mode-local  { background:#1a0800; border-color:#ff6b00; color:#ffaa00; box-shadow:3px 3px 0 #ff6b00; }
.mode-ai     { background:#0a001a; border-color:#7b2fff; color:#c084fc; box-shadow:3px 3px 0 #7b2fff; }

/* ── Chat rows ── */
.chat-row {
    display:flex; align-items:flex-end; margin:0.75rem 0; gap:0.6rem;
    animation:popIn 0.25s cubic-bezier(0.34,1.56,0.64,1) both;
}
@keyframes popIn { from{transform:scale(0.7);opacity:0} to{transform:scale(1);opacity:1} }
.chat-row.user { flex-direction: row-reverse; }
.chat-row.bot  { flex-direction: row; }

.avatar {
    width:42px; height:42px; border-radius:50%; border:3px solid #000;
    display:flex; align-items:center; justify-content:center;
    font-size:1.2rem; flex-shrink:0; box-shadow:3px 3px 0 #000;
}
.bot-avatar  { background:#ff6b00; }
.user-avatar { background:#7b2fff; }

.bubble {
    max-width:68%; padding:0.75rem 1.1rem; font-size:0.97rem; font-weight:700;
    line-height:1.6; border:3px solid #000; border-radius:20px; word-wrap:break-word;
}
.bubble.bot-bubble  { background:#1a0a00; border-color:#ff6b00; border-bottom-left-radius:4px;  box-shadow:4px 4px 0 #ff6b00; color:#fff8f0; }
.bubble.user-bubble { background:#200a3a; border-color:#7b2fff; border-bottom-right-radius:4px; box-shadow:4px 4px 0 #7b2fff; color:#f0e8ff; }

.bubble pre {
    background:#000; border:2px solid #ff6b0055; border-radius:10px;
    padding:0.6rem 0.9rem; margin:0.5rem 0; overflow-x:auto;
    font-size:0.85rem; font-family:'Courier New',monospace; color:#ffcc88;
}
.bubble code {
    background:#ff6b0022; border-radius:5px; padding:0.1rem 0.35rem;
    font-family:'Courier New',monospace; font-size:0.88rem; color:#ffaa55;
}
.math-result {
    background:#ff6b0022; border:2px solid #ff6b00; border-radius:10px;
    padding:0.4rem 0.9rem; margin:0.4rem 0; font-size:1.05rem;
    font-weight:800; color:#ffaa00; display:block;
}
.step-box {
    background:#110500; border-left:4px solid #ff6b00; border-radius:6px;
    padding:0.4rem 0.8rem; margin:0.3rem 0; font-size:0.9rem; color:#ffcc88;
}
.ts {
    font-size:0.68rem; font-weight:800; color:#444;
    align-self:flex-end; margin-bottom:0.2rem;
    letter-spacing:0.04em; text-transform:uppercase;
}

/* ── Thinking dots ── */
.thinking-wrap { display:flex; align-items:flex-end; gap:0.6rem; margin:0.5rem 0; }
.thinking-bubble {
    display:flex; align-items:center; gap:6px; padding:0.65rem 1.1rem;
    background:#1a0a00; border:3px solid #ff6b00; border-radius:20px;
    border-bottom-left-radius:4px; box-shadow:4px 4px 0 #ff6b00;
}
.dot { width:9px; height:9px; border-radius:50%; border:2px solid #000; animation:bounce 1s infinite ease-in-out; }
.dot:nth-child(1) { background:#ff6b00; animation-delay:0s; }
.dot:nth-child(2) { background:#ffaa00; animation-delay:0.18s; }
.dot:nth-child(3) { background:#7b2fff;  animation-delay:0.36s; }
@keyframes bounce { 0%,80%,100%{transform:translateY(0);opacity:.7} 40%{transform:translateY(-9px);opacity:1} }

/* ── Inputs & Buttons ── */
div[data-testid="stTextInput"] input {
    background:#111 !important; border:3px solid #ff6b00 !important;
    border-radius:14px !important; color:#fff !important;
    font-family:'Nunito',sans-serif !important; font-weight:700 !important;
    font-size:0.97rem !important; box-shadow:4px 4px 0 #ff6b00 !important;
    padding:0.6rem 1rem !important;
}
div[data-testid="stTextInput"] input::placeholder { color:#555 !important; }
div[data-testid="stTextInput"] input:focus {
    border-color:#ffaa00 !important; box-shadow:4px 4px 0 #ffaa00 !important; outline:none !important;
}
div[data-testid="stButton"] > button {
    background:#ff6b00 !important; color:#000 !important;
    font-family:'Fredoka One',cursive !important; font-size:1rem !important;
    border:3px solid #000 !important; border-radius:14px !important;
    box-shadow:4px 4px 0 #000 !important; padding:0.55rem 0.8rem !important;
    transition:transform 0.1s,box-shadow 0.1s !important; width:100%;
}
div[data-testid="stButton"] > button:hover  { transform:translate(2px,2px) !important; box-shadow:2px 2px 0 #000 !important; background:#ffaa00 !important; }
div[data-testid="stButton"] > button:active { transform:translate(4px,4px) !important; box-shadow:none !important; }

section[data-testid="stSidebar"] { background:#0d0d0d !important; border-right:4px solid #ff6b00 !important; }
section[data-testid="stSidebar"] * { color:#f5f5f5 !important; }
::-webkit-scrollbar { width:6px; }
::-webkit-scrollbar-track { background:#111; }
::-webkit-scrollbar-thumb { background:#ff6b00; border-radius:99px; }
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  TIER 1 — LOCAL MATH & SCIENCE ENGINE  🧮
#  Works 100% offline. No API needed. Actually smart.
# ═══════════════════════════════════════════════════════════

def safe_eval_math(expr: str):
    """
    Safely evaluate a pure arithmetic expression string.
    Uses Python's AST parser — NO exec/eval on raw strings (secure!).
    Supports: + - * / // % ** and math functions.
    Returns (result, None) or (None, error_string).
    """
    import ast

    # Allowed math functions mapped to real Python math
    SAFE_FUNCS = {
        "sqrt": math.sqrt, "cbrt": lambda x: x**(1/3),
        "abs": abs, "round": round,
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "asin": math.asin, "acos": math.acos, "atan": math.atan,
        "log": math.log, "log2": math.log2, "log10": math.log10,
        "exp": math.exp, "floor": math.floor, "ceil": math.ceil,
        "pi": math.pi, "e": math.e,
        "factorial": math.factorial,
        "gcd": math.gcd,
    }

    # Allowed AST node types (whitelist approach — very safe)
    ALLOWED = (
        ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant,
        ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv,
        ast.Mod, ast.Pow, ast.USub, ast.UAdd,
        ast.Call, ast.Name, ast.Load,
    )

    try:
        tree = ast.parse(expr, mode='eval')
        for node in ast.walk(tree):
            if not isinstance(node, ALLOWED):
                return None, "unsafe expression"
            if isinstance(node, ast.Call):
                if not isinstance(node.func, ast.Name):
                    return None, "no method calls"
                if node.func.id not in SAFE_FUNCS:
                    return None, f"unknown function '{node.func.id}'"

        # Custom eval with only safe names available
        code = compile(tree, "<math>", "eval")
        result = eval(code, {"__builtins__": {}}, SAFE_FUNCS)
        return result, None
    except Exception as ex:
        return None, str(ex)


def solve_linear(a, b):
    """Solve ax + b = 0  →  x = -b/a"""
    if a == 0:
        return None, "coefficient 'a' is 0 — not a linear equation"
    x = -b / a
    return x, None


def solve_quadratic(a, b, c):
    """Solve ax² + bx + c = 0 using the quadratic formula."""
    discriminant = b**2 - 4*a*c
    if discriminant > 0:
        x1 = (-b + math.sqrt(discriminant)) / (2*a)
        x2 = (-b - math.sqrt(discriminant)) / (2*a)
        return (x1, x2), discriminant, "two real roots"
    elif discriminant == 0:
        x = -b / (2*a)
        return (x,), discriminant, "one real root (repeated)"
    else:
        real = -b / (2*a)
        imag = math.sqrt(-discriminant) / (2*a)
        return (complex(real, imag), complex(real, -imag)), discriminant, "two complex roots"


def format_number(n):
    """Format a number cleanly — int if whole, else round to 6 sig figs."""
    if isinstance(n, complex):
        r = format_number(n.real)
        i = format_number(abs(n.imag))
        sign = "+" if n.imag >= 0 else "-"
        return f"{r} {sign} {i}i"
    if isinstance(n, float) and n == int(n):
        return str(int(n))
    if isinstance(n, float):
        return f"{n:.6g}"
    return str(n)


def try_math_engine(user_input: str):
    """
    Master dispatcher for the local math engine.
    Returns a formatted reply string, or None if it's not a math question.

    Handles:
     - Pure arithmetic:   "12 * 34 + 5"
     - With 'calculate':  "calculate 2^10"
     - Square roots:      "sqrt of 144"  /  "square root of 144"
     - Percentages:       "15% of 200"   /  "20 percent of 80"
     - Powers:            "2 to the power of 8"
     - Linear equations:  "solve 3x + 6 = 0"  /  "3x = 9"
     - Quadratic eqs:     "solve x^2 - 5x + 6 = 0"
     - Area/perimeter:    "area of circle radius 5"
     - Unit conversions:  "convert 100 km to miles"
     - Prime check:       "is 97 prime"
     - Fibonacci:         "fibonacci 10"
     - GCD / LCM:         "gcd of 12 and 18"
    """
    raw   = user_input.strip()
    text  = raw.lower()
    steps = []   # step-by-step working lines
    reply = None

    # ── helpers ────────────────────────────────────────────
    def nums(s):
        """Extract all numbers (including decimals) from string s."""
        return [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]

    # ── 1. PERCENTAGE ───────────────────────────────────────
    pct = re.search(r'(\d+\.?\d*)\s*(%|percent(?:age)?)\s+of\s+(\d+\.?\d*)', text)
    if pct:
        p, total = float(pct.group(1)), float(pct.group(3))
        result   = (p / 100) * total
        steps    = [f"{p}% of {total}", f"= ({p} ÷ 100) × {total}", f"= {format_number(result)}"]
        reply    = _format_steps(f"🎯 **Answer: {format_number(result)}**", steps)
        return reply

    # ── 2. SQUARE ROOT / CUBE ROOT ──────────────────────────
    sr = re.search(r'(cube\s+root|cbrt|∛|square\s+root|sqrt|√)\s+(?:of\s+)?(\d+\.?\d*)', text)
    if sr:
        kind = sr.group(1)
        n    = float(sr.group(2))
        if "cube" in kind or "cbrt" in kind or "∛" in kind:
            result = n ** (1/3)
            steps  = [f"∛{n}", f"= {n}^(1/3)", f"= {format_number(result)}"]
        else:
            if n < 0:
                return "bestie sqrt of a negative?? that's imaginary 😭 ur in complex number territory fr"
            result = math.sqrt(n)
            steps  = [f"√{n}", f"= {format_number(result)}"]
        return _format_steps(f"🎯 **Answer: {format_number(result)}**", steps)

    # ── 3. POWER / EXPONENT ─────────────────────────────────
    pw = re.search(r'(\d+\.?\d*)\s+(?:to the\s+)?(?:power\s+of\s+|raised to\s+|\^|to the power of\s+)(\d+\.?\d*)', text)
    if pw:
        base, exp = float(pw.group(1)), float(pw.group(2))
        result    = base ** exp
        steps     = [f"{base}^{exp}", f"= {format_number(result)}"]
        return _format_steps(f"🎯 **Answer: {format_number(result)}**", steps)

    # ── 4. AREA & PERIMETER ─────────────────────────────────
    if "area" in text or "perimeter" in text or "circumference" in text or "volume" in text:
        reply = _geometry(text)
        if reply:
            return reply

    # ── 5. UNIT CONVERSIONS ─────────────────────────────────
    if "convert" in text or " to " in text:
        reply = _unit_convert(text)
        if reply:
            return reply

    # ── 6. PRIME CHECK ──────────────────────────────────────
    pm = re.search(r'is\s+(\d+)\s+(?:a\s+)?prime', text)
    if pm:
        n = int(pm.group(1))
        return _prime_check(n)

    # ── 7. FIBONACCI ────────────────────────────────────────
    fb = re.search(r'fibonacci\s+(?:of\s+|number\s+)?(\d+)', text)
    if fb:
        n = int(fb.group(1))
        return _fibonacci(n)

    # ── 8. GCD / LCM ────────────────────────────────────────
    if "gcd" in text or "greatest common" in text:
        ns = nums(text)
        if len(ns) >= 2:
            a, b = int(ns[0]), int(ns[1])
            g    = math.gcd(a, b)
            return f"🧮 GCD of {a} and {b} is **{g}**\nno cap that's the biggest number that divides both fr 🔥"
    if "lcm" in text or "least common multiple" in text:
        ns = nums(text)
        if len(ns) >= 2:
            a, b = int(ns[0]), int(ns[1])
            lcm  = abs(a*b) // math.gcd(a, b)
            return f"🧮 LCM of {a} and {b} is **{lcm}**\nthat's the smallest number both {a} and {b} divide into 💯"

    # ── 9. FACTORIAL ────────────────────────────────────────
    fc = re.search(r'(\d+)\s*!|factorial\s+(?:of\s+)?(\d+)', text)
    if fc:
        n = int(fc.group(1) or fc.group(2))
        if n > 20:
            return f"bestie {n}! is astronomically large 💀 it's {math.factorial(n)}\nyour calc app can't even handle that no cap 🔥"
        result = math.factorial(n)
        return f"🧮 {n}! = **{result}**\nthat's {n} factorial and she ATE 💅"

    # ── 10. QUADRATIC EQUATION ──────────────────────────────
    # Matches: solve ax^2 + bx + c = 0  (various formats)
    quad = re.search(
        r'solve\s+(-?\d*\.?\d*)\s*x\s*[\^²]\s*2?\s*([+\-]\s*\d*\.?\d*)\s*x\s*([+\-]\s*\d*\.?\d*)\s*=\s*0',
        text
    )
    if not quad:
        quad = re.search(r'(-?\d+\.?\d*)\s*x\s*[²^]2?\s*([+\-]\s*\d+\.?\d*)\s*x\s*([+\-]\s*\d+\.?\d*)\s*=\s*0', text)
    if quad:
        a = float(quad.group(1) or "1")
        b = float(quad.group(2).replace(" ", "") or "0")
        c = float(quad.group(3).replace(" ", "") or "0")
        roots, disc, label = solve_quadratic(a, b, c)
        steps = [
            f"ax² + bx + c = 0",
            f"a={format_number(a)}, b={format_number(b)}, c={format_number(c)}",
            f"discriminant = b² - 4ac = {format_number(b)}² - 4({format_number(a)})({format_number(c)}) = {format_number(disc)}",
        ]
        if len(roots) == 2:
            steps.append(f"x = (-b ± √discriminant) / 2a")
            ans = f"x₁ = {format_number(roots[0])},  x₂ = {format_number(roots[1])}"
        else:
            ans = f"x = {format_number(roots[0])}"
        steps.append(f"→ {label}")
        return _format_steps(f"🎯 **Answer: {ans}**", steps)

    # ── 11. LINEAR EQUATION ─────────────────────────────────
    # Matches: "solve 3x + 6 = 0"  /  "3x = 9"  /  "2x - 4 = 0"
    lin = re.search(r'(-?\d*\.?\d*)\s*x\s*([+\-]\s*\d+\.?\d*)?\s*=\s*(-?\d+\.?\d*)', text)
    if lin:
        a  = float(lin.group(1) if lin.group(1) not in ("", "-") else (lin.group(1) + "1"))
        if a == 0: a = 1.0
        rhs = float(lin.group(3))
        b_raw = lin.group(2)
        b = float(b_raw.replace(" ", "")) if b_raw else 0.0
        # ax + b = rhs  →  ax = rhs - b  →  x = (rhs-b)/a
        x = (rhs - b) / a
        steps = [
            f"{format_number(a)}x + {format_number(b)} = {format_number(rhs)}",
            f"{format_number(a)}x = {format_number(rhs)} - {format_number(b)} = {format_number(rhs-b)}",
            f"x = {format_number(rhs-b)} ÷ {format_number(a)}",
        ]
        return _format_steps(f"🎯 **Answer: x = {format_number(x)}**", steps)

    # ── 12. PURE ARITHMETIC ─────────────────────────────────
    # Strip common words, keep the math expression
    expr = text
    for word in ["calculate", "compute", "what is", "what's", "whats",
                 "evaluate", "solve", "find", "=?", "= ?"]:
        expr = expr.replace(word, "")
    # Normalise common symbols
    expr = expr.replace("^", "**").replace("×", "*").replace("÷", "/").replace("²", "**2").replace("³", "**3")
    expr = expr.strip(" =?")

    result, err = safe_eval_math(expr)
    if result is not None:
        steps = [f"{raw}", f"= {format_number(result)}"]
        return _format_steps(f"🎯 **Answer: {format_number(result)}**", steps)

    return None   # Not a math question — pass to next tier


def _format_steps(answer_line: str, steps: list) -> str:
    """Wrap step-by-step working + answer in a friendly Gen-Z reply."""
    step_text = "\n".join(f"  {s}" for s in steps)
    return (
        f"okay bestie let me cook 🧮🔥\n\n"
        f"```\n{step_text}\n```\n\n"
        f"{answer_line}\n\n"
        f"understood the assignment fr fr 💅"
    )


def _geometry(text: str):
    """Handle area, perimeter, circumference, volume queries."""
    ns = [float(x) for x in re.findall(r'\d+\.?\d*', text)]

    # Circle
    if "circle" in text:
        r = ns[0] if ns else None
        if r is None: return None
        area  = math.pi * r**2
        circ  = 2 * math.pi * r
        if "perimeter" in text or "circumference" in text:
            return (f"📐 Circumference of circle (r={format_number(r)}):\n"
                    f"```\nC = 2πr = 2 × π × {format_number(r)} = {format_number(circ)}\n```\n"
                    f"🎯 **Answer: {format_number(circ)} units**\nslay that formula girlie 🔥")
        return (f"📐 Area of circle (r={format_number(r)}):\n"
                f"```\nA = πr² = π × {format_number(r)}² = {format_number(area)}\n```\n"
                f"🎯 **Answer: {format_number(area):.4f} units²**\nnailed it no cap 💅")

    # Rectangle
    if "rectangle" in text or "rect" in text:
        if len(ns) >= 2:
            l, w = ns[0], ns[1]
            area = l * w
            perim = 2*(l+w)
            if "perimeter" in text:
                return f"📐 Perimeter of rectangle ({l}×{w}):\n```\nP = 2(l+w) = 2({l}+{w}) = {perim}\n```\n🎯 **Answer: {format_number(perim)} units**"
            return f"📐 Area of rectangle ({l}×{w}):\n```\nA = l×w = {l}×{w} = {area}\n```\n🎯 **Answer: {format_number(area)} units²**\nbussin answer fr 🔥"

    # Triangle
    if "triangle" in text:
        if "perimeter" in text and len(ns) >= 3:
            p = sum(ns[:3])
            return f"📐 Perimeter of triangle (sides {ns[0]}, {ns[1]}, {ns[2]}):\n```\nP = {ns[0]}+{ns[1]}+{ns[2]} = {p}\n```\n🎯 **Answer: {format_number(p)} units**"
        if len(ns) >= 2:
            b, h = ns[0], ns[1]
            area = 0.5 * b * h
            return f"📐 Area of triangle (base={b}, height={h}):\n```\nA = ½ × b × h = ½ × {b} × {h} = {area}\n```\n🎯 **Answer: {format_number(area)} units²**\nshe understood the assignment 🔥"

    # Square
    if "square" in text and ns:
        s = ns[0]
        if "perimeter" in text:
            return f"📐 Perimeter of square (side={s}):\n```\nP = 4s = 4×{s} = {4*s}\n```\n🎯 **Answer: {format_number(4*s)} units**"
        return f"📐 Area of square (side={s}):\n```\nA = s² = {s}² = {s**2}\n```\n🎯 **Answer: {format_number(s**2)} units²**"

    # Sphere volume
    if "sphere" in text and ns:
        r = ns[0]
        vol = (4/3) * math.pi * r**3
        return f"📐 Volume of sphere (r={r}):\n```\nV = (4/3)πr³ = (4/3)×π×{r}³ = {vol:.4f}\n```\n🎯 **Answer: {format_number(vol):.4f} units³**\nno cap that's the formula fr 🔥"

    # Cylinder volume
    if "cylinder" in text and len(ns) >= 2:
        r, h = ns[0], ns[1]
        vol = math.pi * r**2 * h
        return f"📐 Volume of cylinder (r={r}, h={h}):\n```\nV = πr²h = π×{r}²×{h} = {vol:.4f}\n```\n🎯 **Answer: {format_number(vol):.4f} units³**"

    return None


def _unit_convert(text: str):
    """Handle common unit conversions."""
    ns = [float(x) for x in re.findall(r'\d+\.?\d*', text)]
    if not ns: return None
    val = ns[0]

    conversions = [
        # (from keyword, to keyword, factor, from_unit, to_unit)
        (["km","kilometer"], ["mile","miles"],     0.621371,  "km",   "miles"),
        (["mile","miles"],   ["km","kilometer"],   1.60934,   "mi",   "km"),
        (["kg","kilogram"],  ["pound","lb"],        2.20462,   "kg",   "lbs"),
        (["pound","lb"],     ["kg","kilogram"],     0.453592,  "lbs",  "kg"),
        (["cm","centimeter"],["inch","inches","in"],0.393701, "cm",   "inches"),
        (["inch","inches"],  ["cm","centimeter"],   2.54,      "in",   "cm"),
        (["meter","metres"], ["feet","foot","ft"],  3.28084,   "m",    "ft"),
        (["feet","foot","ft"],["meter","metres"],   0.3048,    "ft",   "m"),
        (["liter","litre","l"],["gallon","gal"],    0.264172,  "L",    "gal"),
        (["gallon","gal"],   ["liter","litre"],     3.78541,   "gal",  "L"),
        (["celsius","°c"],   ["fahrenheit","°f"],   None,      "°C",   "°F"),
        (["fahrenheit","°f"],["celsius","°c"],      None,      "°F",   "°C"),
    ]

    for frm, to, factor, fu, tu in conversions:
        if any(f in text for f in frm) and any(t in text for t in to):
            if fu == "°C" and tu == "°F":
                result = (val * 9/5) + 32
                return f"🌡️ {format_number(val)}°C = **{format_number(result)}°F**\n(formula: °F = °C × 9/5 + 32) no cap 🔥"
            elif fu == "°F" and tu == "°C":
                result = (val - 32) * 5/9
                return f"🌡️ {format_number(val)}°F = **{format_number(result)}°C**\n(formula: °C = (°F - 32) × 5/9) understood fr 💅"
            else:
                result = val * factor
                return f"📏 {format_number(val)} {fu} = **{format_number(result):.4g} {tu}**\n(factor: ×{factor}) she ate that conversion 🔥"
    return None


def _prime_check(n: int) -> str:
    """Check if n is prime and return a fun Gen-Z reply."""
    if n < 2:
        return f"bestie {n} is not prime 💀 primes gotta be ≥ 2 fr"
    if n == 2:
        return f"yep!! **{n} is prime** 🔥 and she's the only even prime — main character energy fr"
    if n % 2 == 0:
        return f"nah bestie **{n} is NOT prime** 💀 it's even (divisible by 2)"
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return f"nope!! **{n} is NOT prime** 😭 it's divisible by {i} (= {n//i} × {i})"
    return f"YESSS bestie!! **{n} IS prime** 🎉🔥 nothing divides it except 1 and itself — understood the assignment"


def _fibonacci(n: int) -> str:
    """Return the nth Fibonacci number with working shown."""
    if n <= 0:
        return "bestie fibonacci starts at n=1 fr 😭"
    if n > 50:
        return f"n={n} is a LOT bestie 💀 the {n}th fibonacci number is {_fib_fast(n)} — I computed that without even breaking a sweat no cap 🔥"
    seq = [0, 1]
    for _ in range(2, n + 1):
        seq.append(seq[-1] + seq[-2])
    preview = seq[:min(n+1, 12)]
    dots    = "..." if n > 11 else ""
    return (
        f"🌀 Fibonacci sequence up to F({n}):\n"
        f"```\n{', '.join(map(str,preview))}{dots}\n```\n"
        f"🎯 **F({n}) = {seq[n]}**\nthat's it bestie, understood the assignment fr 🔥"
    )

def _fib_fast(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a+b
    return a


# ═══════════════════════════════════════════════════════════
#  TIER 2 — BUILT-IN KNOWLEDGE BASE  📚
#  Expanded Q&A, capitals, science facts, definitions.
#  Works 100% offline.
# ═══════════════════════════════════════════════════════════

# Each entry: list of trigger phrases + a reply
KNOWLEDGE_BASE = [

    # ── CAPITALS ──
    (["capital of india"],          "The capital of India is **New Delhi** 🇮🇳 it's giving history and culture fr"),
    (["capital of france"],         "The capital of France is **Paris** 🇫🇷 the city of lights understood the assignment bestie"),
    (["capital of usa","capital of america","capital of united states"], "The capital of the USA is **Washington, D.C.** 🇺🇸 not New York btw — common L taken by many"),
    (["capital of uk","capital of england","capital of britain"],        "The capital of the UK is **London** 🇬🇧 iconic bestie"),
    (["capital of japan"],          "The capital of Japan is **Tokyo** 🇯🇵 absolutely eating with that skyline fr"),
    (["capital of china"],          "The capital of China is **Beijing** 🇨🇳"),
    (["capital of australia"],      "The capital of Australia is **Canberra** 🇦🇺 — not Sydney!! common L bestie"),
    (["capital of germany"],        "The capital of Germany is **Berlin** 🇩🇪"),
    (["capital of brazil"],         "The capital of Brazil is **Brasília** 🇧🇷 — not Rio!! gotcha bestie 👀"),
    (["capital of canada"],         "The capital of Canada is **Ottawa** 🇨🇦 — not Toronto!! fr fr"),
    (["capital of russia"],         "The capital of Russia is **Moscow** 🇷🇺"),
    (["capital of south africa"],   "South Africa actually has THREE capitals: **Pretoria** (executive), **Cape Town** (legislative), **Bloemfontein** (judicial) 🇿🇦 she said why have one when you can have three??"),

    # ── SCIENCE & MATH FACTS ──
    (["speed of light"],            "The speed of light is **299,792,458 m/s** (≈ 3×10⁸ m/s) in a vacuum 💡 nothing beats it fr — Einstein said so"),
    (["speed of sound"],            "The speed of sound in air is about **343 m/s** (at 20°C) 🔊 way slower than light no cap"),
    (["gravity","gravitational acceleration","g ="], "Earth's gravitational acceleration is **9.8 m/s²** (or 9.81 to be precise) 🌍 drop something and it picks up ~10 m/s every second fr"),
    (["pi value","value of pi","what is pi"], "π (pi) ≈ **3.14159265358979...** 🥧 it's irrational and never repeats — lowkey the most famous number ever"),
    (["euler's number","value of e","what is e"], "Euler's number e ≈ **2.71828182845...** it's the base of natural logarithms and it's everywhere in math fr"),
    (["pythagorean theorem","pythagoras"], "Pythagorean theorem: **a² + b² = c²** 📐 where c is the hypotenuse (longest side) of a right triangle. Pythagoras understood the assignment fr"),
    (["boiling point of water"],    "Water boils at **100°C (212°F)** at standard atmospheric pressure 💧🔥"),
    (["freezing point of water"],   "Water freezes at **0°C (32°F)** ❄️"),
    (["atomic number of hydrogen"], "Hydrogen's atomic number is **1** ⚛️ — it's literally the simplest and most abundant element in the universe fr"),
    (["atomic number of carbon"],   "Carbon's atomic number is **6** ⚛️ — the backbone of all organic chemistry, she's iconic"),
    (["atomic number of oxygen"],   "Oxygen's atomic number is **8** ⚛️ — literally keeping us alive no cap"),
    (["what is dna"],               "DNA (Deoxyribonucleic acid) is the molecule that carries genetic instructions for development, functioning, and reproduction 🧬 basically ur body's instruction manual fr"),
    (["what is photosynthesis"],    "Photosynthesis: plants convert sunlight + CO₂ + water → glucose + oxygen ☀️🌿\n6CO₂ + 6H₂O + light → C₆H₁₂O₆ + 6O₂\nplants are literally eating the sun no cap"),
    (["what is newton's first law","newton's first law"], "Newton's 1st Law: an object stays still (or keeps moving) unless a force acts on it 🍎\naka the law of inertia — the universe said 'we don't move unless we have to' periodt"),
    (["what is newton's second law","f = ma"], "Newton's 2nd Law: **F = ma** (Force = mass × acceleration) 💪\nmore mass or more acceleration = more force fr fr"),
    (["what is newton's third law"], "Newton's 3rd Law: every action has an equal and opposite reaction 🔄\nyou push the wall, the wall pushes back — bestie the wall does NOT miss"),

    # ── GENERAL KNOWLEDGE ──
    (["largest planet","biggest planet"],   "The largest planet in our solar system is **Jupiter** 🪐 — it's so big, 1,300+ Earths could fit inside. main character of the solar system fr"),
    (["smallest planet"],                   "The smallest planet is **Mercury** ☿ — it's even smaller than some moons bestie"),
    (["closest planet to sun"],             "**Mercury** is the closest planet to the Sun ☀️"),
    (["how many planets"],                  "Our solar system has **8 planets**: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune 🪐 (Pluto was demoted in 2006 and we don't talk about it 😭)"),
    (["largest ocean"],                     "The largest ocean is the **Pacific Ocean** 🌊 — covers more than 30% of Earth's surface fr"),
    (["deepest ocean","deepest point"],     "The deepest point is **Challenger Deep** in the Mariana Trench — about **11,000 meters** deep 🌊💀 that's deeper than Mount Everest is tall no cap"),
    (["tallest mountain"],                  "The tallest mountain is **Mount Everest** at **8,848.86 meters** above sea level ⛰️ she said 'I'm the main character' and never looked back"),
    (["longest river"],                     "The longest river is the **Nile River** at ~6,650 km 🌊 flowing through northeastern Africa fr"),
    (["largest country"],                   "The largest country by area is **Russia** 🇷🇺 — covers about 17.1 million km² (11% of Earth's land!!)"),
    (["most spoken language","most widely spoken"], "The most widely spoken language by total speakers is **English** 🌍 but by native speakers it's **Mandarin Chinese** 🇨🇳"),
    (["who invented telephone"],            "The telephone was invented by **Alexander Graham Bell** in **1876** 📞 and we've been blowing people's phones up ever since fr"),
    (["who invented internet"],             "The World Wide Web was invented by **Tim Berners-Lee** in **1989** 🌐 bestie literally changed everything no cap"),
    (["who invented electricity","who discovered electricity"], "Electricity wasn't 'invented' — it's natural! But **Benjamin Franklin** showed lightning is electrical (1752) ⚡ and **Michael Faraday** discovered electromagnetic induction. They ate fr"),
    (["year world war 2","when was world war 2"], "World War II lasted from **1939 to 1945** 🌍 one of the most significant events in modern history"),
    (["year world war 1","when was world war 1"], "World War I lasted from **1914 to 1918** 🌍"),
    (["who is einstein","albert einstein"],  "Albert Einstein (1879–1955) was a German-born physicist who developed the **theory of relativity** and the famous **E = mc²** equation ⚛️ absolute GOAT fr"),
    (["what is ai","what is artificial intelligence"], "AI (Artificial Intelligence) is the simulation of human intelligence by machines 🤖 — basically making computers think, learn, and problem-solve. lowkey how I exist bestie 💅"),
    (["what is machine learning"],          "Machine Learning is a type of AI where systems **learn from data** without being explicitly programmed for each task 🧠 the computer studies patterns and figures stuff out on its own fr"),

    # ── PROGRAMMING ──
    (["what is python"],            "Python is a high-level, beginner-friendly programming language 🐍 known for its clean syntax. Used in AI, data science, web dev — it's everywhere fr"),
    (["what is javascript"],        "JavaScript is the language of the web 🌐 — makes websites interactive. Runs in the browser. Every website u visit uses it bestie no cap"),
    (["what is html"],              "HTML (HyperText Markup Language) is the structure of web pages 🏗️ — it's like the skeleton. Without HTML there's no web fr"),
    (["what is css"],               "CSS (Cascading Style Sheets) is what makes web pages look good 💅 — colors, fonts, layouts. HTML is the skeleton, CSS is the outfit fr"),
    (["what is an api"],            "An API (Application Programming Interface) is how apps talk to each other 📡 like when a weather app asks a server 'yo what's the temp?' — that's an API call fr"),
    (["what is a database"],        "A database is an organised collection of data 🗃️ — like a super smart filing cabinet that computers can search through instantly no cap"),
]


def try_knowledge_base(user_input: str):
    """
    Match user input against the knowledge base.
    Returns a reply string or None.
    """
    text = user_input.lower()
    for triggers, reply in KNOWLEDGE_BASE:
        if any(t in text for t in triggers):
            return reply
    return None


# ═══════════════════════════════════════════════════════════
#  TIER 3 — PERSONALITY / RULE-BASED CHAT  💬
#  Greetings, jokes, mood, farewells — always available.
# ═══════════════════════════════════════════════════════════

CHAT_RESPONSES = {
    "greeting": {
        "keywords": ["hello", "hi", "hey", "hiya", "yo", "wassup", "sup", "howdy"],
        "replies": [
            "YO BESTIE 👋🔥 Vandy's here!! what we solving today — math, facts, or just vibes??",
            "heyyy babe!! 🧡 okay I'm clocked in — math mode, knowledge mode, or chaos mode??",
            "PERIODT you showed up!! 🫶 drop ur question, I'm ready to EAT fr",
        ],
    },
    "joke": {
        "keywords": ["joke", "funny", "make me laugh", "tell me a joke", "humor"],
        "replies": [
            "okay no cap this one SLAPS 💀 — why don't scientists trust atoms? bc they make up EVERYTHING 😭",
            "bro I told my laptop I needed a break and now it keeps sending me Kit-Kat ads 💀 the algorithm ate fr",
            "why do programmers keep dark mode on?? bc LIGHT attracts bugs and we are NOT about that life 🐛🔥",
            "I asked the library for books on paranoia and the librarian whispered 'they're right behind you'… BESTIE I SPRINTED 💀",
            "why was the math book sad?? it had too many **problems** 📚😭 get it?? I'm built different fr",
            "parallel lines have SO much in common… it's a shame they'll never meet 💀 that's lowkey sad bestie",
        ],
    },
    "mood": {
        "keywords": ["sad", "bored", "tired", "stressed", "anxious", "bad day",
                     "not okay", "struggling", "depressed", "lonely"],
        "replies": [
            "bestie I see u 😭🧡 ur feelings are SO valid rn. want a joke to switch the vibe, or just wanna talk??",
            "I'm literally sending u the biggest virtual hug 🫶🔥 u got this, one step at a time fr",
            "okay first of all ur doing amazing even if it doesn't feel like it 💅 we move bestie, we always move",
        ],
    },
    "compliment": {
        "keywords": ["thanks", "thank you", "ur the best", "amazing", "love this", "great job"],
        "replies": [
            "STOPPP ur gonna make me glitch 😭🧡 ur literally the sweetest bestie no cap!!",
            "aww ily too 🫶🔥 don't hype me up too much or I'll think I'm the main character (I already do ngl)",
            "you said THAT and I felt it 💅✨ thank u thank u, ur so valid for this",
        ],
    },
    "farewell": {
        "keywords": ["bye", "goodbye", "see you", "later", "ttyl", "peace out", "gotta go"],
        "replies": [
            "NOOO don't go bestie 😭✌️ okay fine but come back when u have more problems to solve 🔥",
            "TTYL!! go slay ur day, u got this fr fr 💅✨",
            "byeee!! stay safe, stay hydrated, stay unbothered 🔥 come back soon 🧡",
        ],
    },
    "identity": {
        "keywords": ["who are you", "what are you", "your name", "are you a bot", "are you ai"],
        "replies": [
            "I'm VANDY 🔥🤖 — ur fave smart chatbot!! I can do math, answer facts, AND vibe. no API key needed to be smart fr",
            "they call me Vandy 💅 I got a built-in math engine, a whole knowledge base, AND I can connect to Claude AI if u want. pocket-sized bestie with a big brain",
        ],
    },
    "what_can_you_do": {
        "keywords": ["what can you do", "help", "capabilities", "features", "how do you work"],
        "replies": [
            (
                "bestie lemme drop the menu no cap 🍊🔥\n\n"
                "**🧮 MATH (no API needed!!)**\n"
                "  arithmetic, algebra, quadratic equations,\n"
                "  geometry, unit conversions, primes, fibonacci, and more\n\n"
                "**📚 KNOWLEDGE BASE (no API needed!!)**\n"
                "  world capitals, science facts, history, programming\n\n"
                "**🧠 CLAUDE AI BOOST (optional)**\n"
                "  add ur Anthropic key for deeper convos,\n"
                "  complex questions, and open-ended chat\n\n"
                "**💬 PERSONALITY (always on)**\n"
                "  jokes, mood checks, vibes, farewells 🫶\n\n"
                "just type naturally bestie, I'll handle it 💅"
            ),
        ],
    },
}

FALLBACK_OFFLINE = [
    "hmm bestie I'm not sure about that one 🤔 try asking me math, a capital city, a science fact, or type 'help' to see what I got!!",
    "okay that one's a bit outside my offline brain rn 😅 add an Anthropic API key in the sidebar to unlock my full big-brain mode 🧠🔥",
    "I don't have that in my knowledge base yet bestie 💀 try a math problem, capital city, or science question — I eat those fr!!",
]


def try_personality(user_input: str):
    """Match input to personality/chat responses."""
    text = user_input.lower()
    for cat, data in CHAT_RESPONSES.items():
        for kw in data["keywords"]:
            if kw in text:
                return random.choice(data["replies"])
    return None


# ═══════════════════════════════════════════════════════════
#  TIER 3 (OPTIONAL) — CLAUDE API
# ═══════════════════════════════════════════════════════════

VANDY_SYSTEM_PROMPT = """
You are Vandy 🔥 — a Gen-Z AI bestie chatbot that's smart AND fun.
Personality: use Gen-Z slang naturally ("bestie", "no cap", "fr fr", "periodt", "slay", "understood the assignment", "ate", "it's giving", "we move", "lowkey", "bussin", "rizz", "era"). Use emojis naturally. Be warm, enthusiastic, and hype people up.
Skills: answer any question well. Show math working step by step. Format final answers as **Answer: X**.
Keep responses concise unless detailed explanation is needed. You're the math girlie AND the bestie. No cap.
"""


def get_ai_response(messages: list, api_key: str) -> str:
    """Call Claude API with full conversation history."""
    try:
        from anthropic import Anthropic
        client = Anthropic(api_key=api_key)
        api_messages = [
            {"role": m["role"], "content": m["content"]}
            for m in messages if m["role"] in ("user", "assistant")
        ]
        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=1024,
            system=VANDY_SYSTEM_PROMPT,
            messages=api_messages,
        )
        return response.content[0].text
    except Exception as e:
        err = str(e)
        if "401" in err or "api_key" in err.lower() or "authentication" in err.lower():
            return "bestie ur API key is giving L energy 😭 double-check it — should start with `sk-ant-`"
        return f"something went sideways 😅 error: `{err[:100]}`"


# ═══════════════════════════════════════════════════════════
#  MASTER ROUTER  — decides which tier answers
# ═══════════════════════════════════════════════════════════

def get_vandy_response(user_input: str, api_key: str, history: list) -> tuple[str, str]:
    """
    Route the user's message through all tiers in order.
    Returns (reply_text, mode_label) where mode_label describes which tier answered.

    Priority:
      1. Local math engine  → fast, step-by-step, no API
      2. Knowledge base     → facts, capitals, science
      3. Personality chat   → greetings, jokes, mood
      4. Claude API         → if key provided, handles everything else
      5. Offline fallback   → if no API key
    """
    # Tier 1 — Math engine
    math_reply = try_math_engine(user_input)
    if math_reply:
        return math_reply, "local"

    # Tier 2 — Knowledge base
    kb_reply = try_knowledge_base(user_input)
    if kb_reply:
        return kb_reply, "local"

    # Tier 3 — Personality
    chat_reply = try_personality(user_input)
    if chat_reply:
        return chat_reply, "local"

    # Tier 4 — Claude API (optional)
    if api_key:
        ai_reply = get_ai_response(history, api_key)
        return ai_reply, "ai"

    # Tier 5 — Offline fallback
    return random.choice(FALLBACK_OFFLINE), "local"


# ═══════════════════════════════════════════════════════════
#  MARKDOWN → HTML RENDERER
# ═══════════════════════════════════════════════════════════

def render_markdown(text: str) -> str:
    """Convert markdown to styled HTML for chat bubbles."""
    # Fenced code blocks
    text = re.sub(
        r'```(\w*)\n?(.*?)```',
        lambda m: f'<pre><code>{m.group(2).strip()}</code></pre>',
        text, flags=re.DOTALL
    )
    # Inline code
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    # Bold
    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
    # Italic
    text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
    # Math result lines
    lines = text.split('\n')
    out = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('<b>Answer:') or stripped.startswith('Answer:') or stripped.startswith('🎯'):
            line = f'<div class="math-result">{stripped}</div>'
        elif stripped.startswith('  ') or stripped.startswith('Step'):
            line = f'<div class="step-box">{stripped.strip()}</div>'
        out.append(line)
    return '<br>'.join(out)


# ═══════════════════════════════════════════════════════════
#  SESSION STATE
# ═══════════════════════════════════════════════════════════

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "YO BESTIE 🔥👋 welcome to **Vandy v3.0** — I just got a MASSIVE brain upgrade!!\n\n"
                "I don't even need an API key to be smart anymore fr:\n"
                "**🧮 Math** — arithmetic, algebra, quadratics, geometry, conversions\n"
                "**📚 Knowledge** — capitals, science, history, programming facts\n"
                "**🧠 Claude AI** — add ur key in the sidebar for even deeper convos\n\n"
                "try: *solve x² - 5x + 6 = 0* or *area of circle radius 7* or *capital of Australia* 🍊✨"
            ),
            "time": time.strftime("%H:%M"),
        }
    ]

if "thinking" not in st.session_state:
    st.session_state.thinking = False


# ═══════════════════════════════════════════════════════════
#  HEADER
# ═══════════════════════════════════════════════════════════

api_key_active = st.session_state.get("api_key", "").strip()
mode_badge = (
    '<span class="pill pill-green"><span class="status-dot dot-green"></span> AI MODE ON</span>'
    if api_key_active else
    '<span class="pill pill-orange"><span class="status-dot dot-orange"></span> LOCAL BRAIN</span>'
)

st.markdown(f"""
<div class="app-header">
    <h1>🔥 Vandy</h1>
    <div class="sub">smart af • no cap • math girlie era</div>
    <br>
    <span class="pill pill-orange"><span class="status-dot dot-orange"></span> online &amp; EATING</span>
    {mode_badge}
</div>
<hr class="divider">
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  CHAT DISPLAY
# ═══════════════════════════════════════════════════════════

chat_container = st.container()
with chat_container:
    for msg in st.session_state.messages:
        content_html = render_markdown(msg["content"])
        if msg["role"] == "user":
            st.markdown(f"""
            <div class="chat-row user">
                <div class="ts">{msg['time']}</div>
                <div class="bubble user-bubble">{content_html}</div>
                <div class="avatar user-avatar">🧑</div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-row bot">
                <div class="avatar bot-avatar">🤖</div>
                <div class="bubble bot-bubble">{content_html}</div>
                <div class="ts">{msg['time']}</div>
            </div>""", unsafe_allow_html=True)

    if st.session_state.thinking:
        st.markdown("""
        <div class="thinking-wrap">
            <div class="avatar bot-avatar">🤖</div>
            <div class="thinking-bubble">
                <div class="dot"></div><div class="dot"></div><div class="dot"></div>
            </div>
        </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  SEND HANDLER
# ═══════════════════════════════════════════════════════════

def handle_send():
    user_text = st.session_state.user_input.strip()
    if not user_text:
        return

    now     = time.strftime("%H:%M")
    api_key = st.session_state.get("api_key", "").strip()

    st.session_state.messages.append({"role": "user", "content": user_text, "time": now})
    st.session_state.user_input = ""
    st.session_state.thinking   = True

    # Tiny delay for Tiers 1-3 (fast local), longer for API
    delay = random.uniform(0.3, 0.7)

    # Build API history (only role + content)
    history = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages
        if m["role"] in ("user", "assistant")
    ]

    time.sleep(delay)
    reply, mode = get_vandy_response(user_text, api_key, history)

    st.session_state.messages.append({
        "role": "assistant", "content": reply, "time": time.strftime("%H:%M")
    })
    st.session_state.thinking = False


# ═══════════════════════════════════════════════════════════
#  INPUT BAR
# ═══════════════════════════════════════════════════════════

st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
col1, col2 = st.columns([5, 1])
with col1:
    st.text_input(
        label="msg",
        placeholder="try: solve x²-5x+6=0  •  capital of japan  •  sqrt of 144  •  or just vibe 🔥",
        key="user_input",
        on_change=handle_send,
        label_visibility="collapsed",
    )
with col2:
    if st.button("SEND 🔥", use_container_width=True):
        handle_send()


# ═══════════════════════════════════════════════════════════
#  SIDEBAR
# ═══════════════════════════════════════════════════════════

with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding:0.5rem 0 0.8rem;'>
        <div style='font-family:"Fredoka One",cursive; font-size:2rem; color:#ff6b00;
                    text-shadow:3px 3px 0 #000; margin-bottom:0.2rem;'>🔥 Vandy</div>
        <div style='font-size:0.78rem; font-weight:800; color:#ffaa00;
                    text-transform:uppercase; letter-spacing:0.1em;'>smart af • no cap</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── How tiers work ──
    st.markdown("""
    <div style='font-size:0.78rem; font-weight:700; line-height:1.9; color:#ccc;'>
        <div style='color:#ff6b00; font-weight:800; text-transform:uppercase; font-size:0.82rem; margin-bottom:0.3rem;'>🧠 HOW I THINK</div>
        <span style='color:#ff6b00;'>①</span> Math engine (always on)<br>
        <span style='color:#ff6b00;'>②</span> Knowledge base (always on)<br>
        <span style='color:#7b2fff;'>③</span> Claude AI (optional key below)
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── API Key ──
    st.markdown(
        "<div style='font-weight:800; color:#7b2fff; font-size:0.85rem;"
        "text-transform:uppercase; letter-spacing:0.06em;'>🔑 CLAUDE API (optional)</div>",
        unsafe_allow_html=True
    )
    st.text_input(
        label="api", placeholder="sk-ant-api03-... (optional bestie)",
        type="password", key="api_key", label_visibility="collapsed",
    )
    if st.session_state.get("api_key", "").strip():
        st.markdown("<div style='color:#4ade80; font-weight:800; font-size:0.8rem;'>✅ AI mode unlocked fr!!</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div style='color:#888; font-weight:700; font-size:0.78rem;'>➡️ works fine without it too 💅</div>", unsafe_allow_html=True)

    st.markdown("---")

    # ── Quick prompts ──
    st.markdown(
        "<div style='font-weight:800; color:#ff6b00; font-size:0.9rem;"
        "text-transform:uppercase; letter-spacing:0.06em; margin-bottom:0.4rem;'>⚡ QUICK SHOTS</div>",
        unsafe_allow_html=True
    )

    quick_prompts = [
        ("🧮 (12 + 5) × 3 - 7",         "(12 + 5) * 3 - 7"),
        ("📐 area of circle radius 5",    "area of circle radius 5"),
        ("🔣 solve x² - 5x + 6 = 0",     "solve x^2 - 5x + 6 = 0"),
        ("🌡️ 100°C to Fahrenheit",        "convert 100 celsius to fahrenheit"),
        ("🔢 is 97 prime?",               "is 97 prime"),
        ("🌀 fibonacci 10",               "fibonacci 10"),
        ("🌍 capital of Australia",       "capital of australia"),
        ("⚛️ what is photosynthesis",     "what is photosynthesis"),
        ("💀 tell me a joke",             "tell me a joke"),
        ("🔥 what can you do?",           "what can you do"),
    ]

    for label, prompt in quick_prompts:
        if st.button(label, key=f"q_{label}", use_container_width=True):
            api_key = st.session_state.get("api_key", "").strip()
            now = time.strftime("%H:%M")
            st.session_state.messages.append({"role": "user", "content": prompt, "time": now})
            st.session_state.thinking = True
            time.sleep(random.uniform(0.3, 0.7))
            history = [
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
                if m["role"] in ("user", "assistant")
            ]
            reply, _ = get_vandy_response(prompt, api_key, history)
            st.session_state.messages.append({
                "role": "assistant", "content": reply, "time": time.strftime("%H:%M")
            })
            st.session_state.thinking = False
            st.rerun()

    st.markdown("---")

    if st.button("🗑️ clear chat bestie", use_container_width=True):
        st.session_state.messages = [{
            "role": "assistant",
            "content": "okay fresh slate!! 🧹✨ what we solving bestie??",
            "time": time.strftime("%H:%M"),
        }]
        st.rerun()

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.72rem; color:#444; line-height:1.9; font-weight:700;'>
        Vandy v3.0 🔥<br>
        local brain: always on 🧠<br>
        Claude AI: optional ✨<br>
        built w Streamlit 🎈<br>
        math girlie era 💅
    </div>
    """, unsafe_allow_html=True)