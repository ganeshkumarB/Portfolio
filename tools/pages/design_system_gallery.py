"""Design system & components gallery (design-system.html).

The SalesIQ system from the Design System case study, rendered live from its own CSS package (assets/css/ds-system.css):
tokens first, then every component with its variants and states, under one Theme / Platform control. Token values and
counts are read from the package at build time, so the page never claims a number the CSS does not hold.
The last section ("This site") documents the Studio design itself; it is rendered only by the Studio builder
(tools/s/build_s_pages.py reads PAGE["studio_sections"]), because its specimens are Studio components.
"""
import pathlib, re
from pages._info import *

ROOT_ = pathlib.Path(__file__).resolve().parents[2]
PKG = (ROOT_ / "assets/css/ds-system.css").read_text()
MOTION = pathlib.Path.home() / "Documents/GitHub/portfolio-motion"
SHELL_PATH = next((p for p in (MOTION / "_home/s/s-shell.css", ROOT_ / "s-shell.css") if p.exists()), None)
SHELL = SHELL_PATH.read_text() if SHELL_PATH else ""

# ---------------------------------------------------------------- the package, read
def block(src, sel):
    """The declarations of the first rule with this selector (token blocks hold no braces, so the rule ends at the first '}')."""
    m = re.search(r"(?m)^\s*" + re.escape(sel) + r"\s*\{", src)
    a = m.end()
    return src[a:src.index("}", a)]

LIGHT = dict(re.findall(r"--(ds-[\w-]+):\s*([^;]+);", block(PKG, ".dsx")))
DARK = dict(re.findall(r"--(ds-[\w-]+):\s*([^;]+);", block(PKG, '.dsx[data-theme="dark"]')))
TOKEN_COUNT = len(LIGHT)
PRIM = {}
for k, v in LIGHT.items():
    m = re.match(r"ds-(brand|neutral|green|amber|red|sky)-(\d+)$", k)
    if m: PRIM.setdefault(m.group(1), []).append((m.group(2), v))
SEM = {g: [(k, v) for k, v in LIGHT.items() if k.startswith(f"ds-color-{g}-")] for g in ("bg", "text", "border")}
SPACE = [(k.split("-")[-1], v) for k, v in LIGHT.items() if re.match(r"ds-space-\d+$", k) and v != "0px"]
RADIUS = [(k.split("-")[-1], v) for k, v in LIGHT.items() if k.startswith("ds-radius-") and v != "0px"]
TYPE = [("display", "Display"), ("h1", "H1"), ("h2", "H2"), ("h3", "H3"), ("h4", "H4"), ("body-lg", "Body large"), ("body", "Body"), ("body-sm", "Body small"), ("label", "Label"), ("caption", "Caption"), ("code", "Code")]

def lum(hex_):
    h = hex_.lstrip("#")[:6]
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)

def on(hex_): return "#0F172A" if lum(hex_) > .35 else "#fff"
def ref(v): return re.sub(r"^var\(--ds-|\)$", "", v)

# ---------------------------------------------------------------- icons (24px strokes, currentColor)
P = {
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>', "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "warn": '<path d="M12 3 2.5 20h19L12 3Z"/><path d="M12 10v4M12 17h.01"/>', "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>', "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "send": '<path d="M4 12 20 4l-4 16-4-7-8-1Z"/>', "clip": '<path d="m21 11-8.5 8.5a5 5 0 0 1-7-7L14 4a3.3 3.3 0 0 1 4.7 4.7L10 17.5a1.7 1.7 0 0 1-2.4-2.4L15.5 7"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4V5Z"/>', "home": '<path d="M3 11 12 4l9 7v9h-6v-6H9v6H3v-9Z"/>',
    "inbox": '<path d="M3 13h5l2 3h4l2-3h5"/><path d="M5 5h14l2 8v6H3v-6l2-8Z"/>', "sliders": '<path d="M4 6h16M4 12h16M4 18h16"/><circle cx="9" cy="6" r="2"/><circle cx="15" cy="12" r="2"/><circle cx="9" cy="18" r="2"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 20a8 8 0 0 1 16 0"/>', "star": '<path d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4 6.1 20.5l1.2-6.5L2.5 9.4l6.6-.9Z"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>', "file": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/><path d="M14 3v5h5"/>',
    "bell": '<path d="M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15L6 16Z"/><path d="M10 20a2 2 0 0 0 4 0"/>', "more": '<circle cx="5" cy="12" r="1.5"/><circle cx="12" cy="12" r="1.5"/><circle cx="19" cy="12" r="1.5"/>',
    "emoji": '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5a4.5 4.5 0 0 0 7 0M9 10h.01M15 10h.01"/>',
    "branch": '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M6 8.5v2a3 3 0 0 0 3 3h6a3 3 0 0 0 3-3v-2M12 13.5v2"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>', "download": '<path d="M12 4v11M7 10l5 5 5-5M4 20h16"/>', "play": '<path d="M7 4.5v15l12-7.5-12-7.5Z"/>',
    "moon": '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/>', "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
    "desktop": '<rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M8 20h8M12 16.5V20"/>', "tablet": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M11 17.5h2"/>',
    "mobile": '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18h2"/>',
}
def ico(n, cls="ds-icon"): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{P[n]}</svg>'

# ---------------------------------------------------------------- building blocks
def item(title, text, body, n=None):
    """One component: name, what it is for, how many variants are shown, then its specimen plate."""
    return (f'<article class="dg-item"><div class="dg-item__head"><h3>{esc(title)}</h3>' + (f'<span class="dg-item__n">{esc(n)}</span>' if n else "")
            + f'<p>{text}</p></div>{body}</article>')

def dsx(*rows, cls=""):
    return f'<div class="dg-spec{(" " + cls) if cls else ""}"><div class="dsx" data-theme="light" data-platform="desktop">' + "".join(rows) + "</div></div>"

def row(label, html_, mod=""):
    return f'<div class="dg-row"><span class="dg-row__l">{esc(label)}</span><div class="dg-row__c{(" " + mod) if mod else ""}">{html_}</div></div>'

def tag(html_, label, col=False):
    return f'<span class="dg-tag{" dg-tag--col" if col else ""}">{html_}<small>{esc(label)}</small></span>'

def copybtn(name, inner, cls, style="", extra=""):
    return f'<button type="button" class="{cls}" data-copy="--{name}" aria-label="Copy --{name}"{style}{extra}>{inner}</button>'

def group(*items): return '<div class="dg-group">' + "".join(items) + "</div>"

# ---------------------------------------------------------------- 01 · foundations
def ramps():
    """One row per primitive family: the family name in the label column, its steps as swatches."""
    return "".join(row(fam.capitalize(), '<div class="dg-ramp__s">' + "".join(copybtn(f"ds-{fam}-{s}", f"<span>{s}</span>", "dg-sw", f' style="--c:{v};--on:{on(v)}"') for s, v in steps) + "</div>")
                   for fam, steps in PRIM.items())

def semantics(g):
    out = []
    for k, v in SEM[g]:
        short = k.replace(f"ds-color-{g}-", "")
        out.append(copybtn(k, f'<i style="--c:var(--{k})"></i><span>{short}</span><small>{ref(v)} · {ref(DARK.get(k, v))}</small>', ""))
    return f'<div class="dg-sem">' + "".join(out) + "</div>"

def type_rows():
    out = []
    for k, name in TYPE:
        fs, lh = LIGHT.get(f"ds-font-size-{k}", ""), LIGHT.get(f"ds-line-height-{k}", "")
        sample = "const token = read(name);" if k == "code" else "Every component, live."
        out.append(f'<div class="dg-type__r"><span>{esc(name)}</span><span class="ds-{k}">{sample}</span>'
                   f'<span class="dg-type__v" data-ft="{fs} / {lh}">{fs} / {lh}</span></div>')
    return '<div class="dg-type">' + "".join(out) + "</div>"

def space_scale():
    return '<div class="dg-scale">' + "".join(copybtn(f"ds-space-{s}", f'<i style="--w:{v}"></i>space-{s}<small>{v}</small>', "") for s, v in SPACE) + "</div>"

def radius_scale():
    return '<div class="dg-scale">' + "".join(copybtn(f"ds-radius-{s}", f'<b style="--r:{v}"></b>radius-{s}<small>{v}</small>', "") for s, v in RADIUS) + "</div>"

def shadows():
    return '<div class="dg-scale">' + "".join(copybtn(f"ds-shadow-{s}", f'<u style="--s:var(--ds-shadow-{s})"></u>shadow-{s}', "") for s in ("1", "2", "3")) + "</div>"

def live_kv(items):
    return '<div class="dg-kv">' + "".join(f'<div>{esc(lbl)}<b data-cv="--{k}">{LIGHT.get(k, "")}</b></div>' for lbl, k in items) + "</div>"

def motion():
    d = "".join(f'<button type="button" class="dg-motion__b" data-dur="--ds-duration-{k}"><span class="dg-motion__d" style="--t:{LIGHT.get("ds-duration-" + k, "")}"></span>duration-{k} · {LIGHT.get("ds-duration-" + k, "")}<small>Click to play</small></button>' for k in ("fast", "base"))
    return f'<div class="dg-motion">{d}<span class="dg-tag dg-tag--col"><span class="dg-focus">Focus ring</span><small>focus-ring · {esc(LIGHT.get("ds-ease", ""))} ease</small></span></div>'

FOUNDATIONS = group(
    item("Colour", "Six primitive ramps carry the values; semantic tokens give each a role, and only roles reach a component. Switch the theme: the roles keep their names and swap their primitives.",
         dsx(ramps(),
             row("Background", semantics("bg"), "dg-row__c--col"), row("Text", semantics("text"), "dg-row__c--col"), row("Border", semantics("border"), "dg-row__c--col")),
         f"{sum(len(v) for v in PRIM.values())} primitives · {sum(len(v) for v in SEM.values())} roles"),
    item("Typography", "Inter at eleven steps, each a size and a line-height token. The scale steps down for tablet and again for mobile; the values on the right are measured from the specimen.",
         dsx(row("Scale", type_rows(), "dg-row__c--col")), f"{len(TYPE)} styles"),
    item("Spacing, radius and elevation", "A 4px grid, seven radii from 4px to full round, and three shadow levels. Click a token to copy its name.",
         dsx(row("Space", space_scale()), row("Radius", radius_scale()), row("Shadow", shadows())),
         f"{len(SPACE)} spaces · {len(RADIUS)} radii · 3 shadows"),
    item("Platform and motion", "Control heights, margins and the grid change with the platform; durations and the easing curve do not. These values are read live from the system's CSS.",
         dsx(row("Controls", live_kv([("Control · sm", "ds-control-height-sm"), ("Control · md", "ds-control-height-md"), ("Control · lg", "ds-control-height-lg")]), "dg-row__c--col"),
             row("Layout", live_kv([("Margin", "ds-layout-margin"), ("Gutter", "ds-layout-gutter"), ("Columns", "ds-layout-columns"), ("Max width", "ds-layout-max-width"), ("Section gap", "ds-layout-section-gap")]), "dg-row__c--col"),
             row("Motion", motion(), "dg-row__c--col"))),
)

# ---------------------------------------------------------------- 02 · actions
def btn(label, mod="", extra="", icon=None, cls=""):
    return f'<button type="button" class="ds-btn {mod} {cls}"{extra}>{ico(icon) if icon else ""}{label}</button>'

BUTTON = item("Button", "One component, four intents. Primary is the single action of a view; secondary and ghost step back; danger is kept for irreversible actions.",
    dsx(row("Variants", btn("Primary", "ds-btn--primary") + btn("Secondary", "ds-btn--secondary") + btn("Ghost", "ds-btn--ghost") + btn("Danger", "ds-btn--danger")),
        row("Sizes", btn("Small", "ds-btn--primary ds-btn--sm") + btn("Medium", "ds-btn--primary") + btn("Large", "ds-btn--primary ds-btn--lg")),
        row("With icon", btn("Add agent", "ds-btn--primary", icon="plus") + btn("Export", "ds-btn--secondary", icon="download") + btn("Start chat", "ds-btn--ghost", icon="chat")),
        row("States", tag(btn("Hover", "ds-btn--primary is-hover"), "hover") + tag(btn("Focus", "ds-btn--primary is-focus"), "focus") + tag(btn("Pressed", "ds-btn--primary is-pressed"), "pressed")
            + tag(btn("Disabled", "ds-btn--primary", " disabled"), "disabled") + tag(f'<button type="button" class="ds-btn ds-btn--primary" aria-busy="true"><span class="ds-spinner"></span>Saving</button>', "busy"))),
    "4 variants · 3 sizes · 5 states")

ICON_BTN = item("Icon button", "A square button for one familiar action. Always carries an accessible name; the tooltip repeats it on hover.",
    dsx(row("Variants", f'<button type="button" class="ds-icon-btn" aria-label="Search">{ico("search")}</button><button type="button" class="ds-icon-btn ds-icon-btn--outline" aria-label="Settings">{ico("sliders")}</button><button type="button" class="ds-icon-btn ds-icon-btn--primary" aria-label="Send">{ico("send")}</button>'),
        row("Sizes", f'<button type="button" class="ds-icon-btn ds-icon-btn--outline ds-icon-btn--sm" aria-label="More">{ico("more")}</button><button type="button" class="ds-icon-btn ds-icon-btn--outline" aria-label="More">{ico("more")}</button>'),
        row("States", tag(f'<button type="button" class="ds-icon-btn ds-icon-btn--outline" aria-label="Notifications" disabled>{ico("bell")}</button>', "disabled"))),
    "3 variants · 2 sizes")

CHIP = item("Quick reply", "A chip the visitor taps instead of typing. A pressed chip shows the answer that was chosen; the rest stay as a record.",
    dsx(row("Variants", '<button type="button" class="ds-chip">Pricing</button><button type="button" class="ds-chip">' + ico("bolt") + 'Talk to sales</button><button type="button" class="ds-chip" aria-pressed="true">Yes, that helped</button>'),
        row("States", tag('<button type="button" class="ds-chip is-focus">Focus</button>', "focus") + tag('<button type="button" class="ds-chip" disabled>Disabled</button>', "disabled"))),
    "2 variants · 3 states")

LAUNCHER = item("Chat launcher", "The one component every visitor sees. Label or round, with the unread count; offline turns it to the inverse colour and the copy to 'Leave a message'.",
    dsx(row("Variants", f'<button type="button" class="ds-launcher">{ico("chat")}Chat with us</button><button type="button" class="ds-launcher ds-launcher--round" aria-label="Chat with us">{ico("chat")}</button>'
                        f'<button type="button" class="ds-launcher ds-launcher--round" aria-label="Chat with us, 3 unread">{ico("chat")}<span class="ds-launcher__count">3</span></button><button type="button" class="ds-launcher ds-launcher--offline">{ico("chat")}Leave a message</button>')),
    "3 variants")

ACTIONS = group(BUTTON, ICON_BTN, CHIP, LAUNCHER)

# ---------------------------------------------------------------- 03 · inputs
def field(label, ph, mod="", hint=None, icon=None, value=None, extra=""):
    inp = f'<input type="text" placeholder="{esc(ph)}"' + (f' value="{esc(value)}"' if value else "") + extra + ' />'
    return (f'<label class="ds-field {mod}"><span class="ds-field__label">{esc(label)}</span><span class="ds-field__control">{ico(icon) if icon else ""}{inp}</span>'
            + (f'<span class="ds-field__hint">{esc(hint)}</span>' if hint else "") + "</label>")

INPUT = item("Input", "Label above, hint below, one control between them. Validation changes the border and the hint, never the label; read-only draws a dashed border so it is not mistaken for disabled.",
    dsx(row("Variants", field("Department name", "Sales", hint="Shown to visitors in the chat window.") + field("Search visitors", "Name, email or page", icon="search") + field("Operator ID", "", "ds-field--sm", value="OP-2041") + '<label class="ds-field"><span class="ds-field__label">Welcome message</span><textarea class="ds-textarea" placeholder="Hi, how can we help today?"></textarea></label>', "dg-row__c--grid"),
        row("States", field("Hover", "Enter a value", "is-hover") + field("Focus", "Enter a value", "is-focus") + field("Error", "", "ds-field--error", hint="Enter an email address with an @.", value="ganesh.zoho") + field("Success", "", "ds-field--success", hint="Domain verified.", value="zylker.com")
            + field("Read-only", "", "ds-field--readonly", value="portal-7f3a9", extra=" readonly") + field("Disabled", "Not available on this plan", "ds-field--disabled", extra=" disabled"), "dg-row__c--grid")),
    "4 variants · 6 states")

def check(label, typ="checkbox", extra="", mod="", name="g"):
    return f'<label class="ds-check {mod}"><input type="{typ}" name="{name}"{extra} /> {esc(label)}</label>'

CHECK = item("Checkbox and radio", "Checkbox for any number of options, radio for one of a set. Indeterminate stands for a parent whose children disagree.",
    dsx(row("Checkbox", check("Email") + check("Push", extra=" checked") + check("All channels", extra=" data-indeterminate")),
        row("Radio", check("Round robin", "radio", " checked", name="r1") + check("Least busy", "radio", name="r1") + check("Manual", "radio", name="r1")),
        row("States", tag(check("Disabled", extra=" disabled"), "disabled") + tag(check("Disabled, on", extra=" checked disabled"), "disabled · checked") + tag(check("Required", mod="ds-check--error"), "error"))),
    "2 variants · 5 states")

SWITCH = item("Switch", "For a setting that applies the moment it is flipped. Anything that needs a Save button is a checkbox instead.",
    dsx(row("Variants", '<label class="ds-switch"><input type="checkbox" /> Notify on new chat</label><label class="ds-switch"><input type="checkbox" checked /> Auto-assign</label><label class="ds-switch ds-switch--sm"><input type="checkbox" checked /> Small</label>'),
        row("States", tag('<label class="ds-switch"><input type="checkbox" disabled /> Disabled</label>', "disabled") + tag('<label class="ds-switch"><input type="checkbox" checked disabled /> Disabled, on</label>', "disabled · on"))),
    "2 sizes · 2 states")

def composer(mod="", ph="Type a reply…", chips=False, hint=None, extra=""):
    tb = f'<textarea placeholder="{esc(ph)}" aria-label="Message"{extra}></textarea>'
    ch = '<div class="ds-composer__chips"><button type="button" class="ds-chip">Order status</button><button type="button" class="ds-chip">Talk to a person</button></div>' if chips else ""
    bar = (f'<div class="ds-composer__bar"><button type="button" class="ds-icon-btn ds-icon-btn--sm" aria-label="Attach a file"{extra}>{ico("clip")}</button><button type="button" class="ds-icon-btn ds-icon-btn--sm" aria-label="Insert emoji"{extra}>{ico("emoji")}</button>'
           f'<button type="button" class="ds-btn ds-btn--primary ds-btn--sm"{extra}>{ico("send")}Send</button></div>')
    return f'<div class="ds-composer {mod}">{ch}{tb}{bar}' + (f'<span class="ds-composer__hint">{esc(hint)}</span>' if hint else "") + "</div>"

COMPOSER = item("Composer", "Where the operator writes. Quick replies sit above the text; a private note turns the whole box amber and dashed so it cannot be mistaken for a message to the visitor.",
    dsx(row("Variants", composer() + composer(chips=True, ph="Choose a reply or type your own"), "dg-row__c--grid"),
        row("States", composer("ds-composer--note", "Add a private note for the team") + composer("ds-composer--error", hint="The file is over 25 MB.") + composer("ds-composer--disabled", "This conversation is closed", extra=" disabled"), "dg-row__c--grid")),
    "2 variants · 3 states")

def rating():
    stars = "".join(f'<input type="radio" id="st{i}" name="stars"{" checked" if i == 4 else ""} /><label for="st{i}" aria-label="{i} star{"s" if i > 1 else ""}">{ico("star")}</label>' for i in range(1, 6))
    faces = "".join(f'<input type="radio" id="em{i}" name="emoji"{" checked" if i == 4 else ""} /><label for="em{i}" aria-label="{l}">{e}</label>' for i, (e, l) in enumerate([("😞", "Very unhappy"), ("😕", "Unhappy"), ("😐", "Neutral"), ("🙂", "Happy"), ("😍", "Delighted")], 1))
    return tag(f'<fieldset class="ds-rating ds-rating--stars"><legend class="dg-sr">Rate the chat</legend>{stars}</fieldset>', "stars", True) + tag(f'<fieldset class="ds-rating ds-rating--emoji"><legend class="dg-sr">How was the chat?</legend>{faces}</fieldset>', "emoji", True)

RATING = item("Rating", "Asked once, at the end of a chat. Stars for a score, faces when the question is about how it felt. Keyboard users move with the arrow keys, as in any radio group.",
    dsx(row("Variants", rating())), "2 variants")

INPUTS = group(INPUT, CHECK, SWITCH, COMPOSER, RATING)

# ---------------------------------------------------------------- 04 · display
def badge(label, mod=""): return f'<span class="ds-badge {mod}">{esc(label)}</span>'
BADGE = item("Badge", "A small status with a dot. Tinted by default; solid only where it has to be read on a busy surface, such as a count on a tab.",
    dsx(row("Tinted", badge("Draft") + badge("New", "ds-badge--brand") + badge("Online", "ds-badge--success") + badge("Waiting", "ds-badge--warning") + badge("Missed", "ds-badge--danger") + badge("Bot", "ds-badge--info")),
        row("Solid", badge("Draft", "ds-badge--solid") + badge("New", "ds-badge--solid ds-badge--brand") + badge("Online", "ds-badge--solid ds-badge--success") + badge("Waiting", "ds-badge--solid ds-badge--warning") + badge("Missed", "ds-badge--solid ds-badge--danger") + badge("Bot", "ds-badge--solid ds-badge--info"))),
    "6 tones · 2 styles")

def avatar(init, mod="", status=None): return f'<span class="ds-avatar {mod}"' + (f' data-status="{status}"' if status else "") + f'>{init}</span>'
AVATAR = item("Avatar", "Initials on the brand tint when there is no photo. The presence dot borrows its colours from the status tokens, so it always agrees with the operator status component.",
    dsx(row("Sizes", tag(avatar("GK", "ds-avatar--xs"), "xs") + tag(avatar("GK", "ds-avatar--sm"), "sm") + tag(avatar("GK"), "md") + tag(avatar("GK", "ds-avatar--lg"), "lg") + tag(avatar("GK", "ds-avatar--xl"), "xl")),
        row("Presence", tag(avatar("PS", status="online"), "online") + tag(avatar("AK", status="away"), "away") + tag(avatar("ML", status="busy"), "busy") + tag(avatar("RJ", status="offline"), "offline"))),
    "5 sizes · 4 statuses")

def card(mod="", media=False, extra="", title="Weekly report", text="Chats, response time and ratings for every department, every Monday at 9:00.", actions=True):
    m = '<div class="ds-card__media"></div>' if media else ""
    a = f'<div class="ds-card__actions">{btn("Open", "ds-btn--primary ds-btn--sm")}{btn("Schedule", "ds-btn--ghost ds-btn--sm")}</div>' if actions else ""
    return f'<div class="ds-card {mod}"{extra}>{m}<h4 class="ds-card__title">{esc(title)}</h4><p class="ds-card__text">{esc(text)}</p>{a}</div>'

CARD = item("Card", "A raised surface with a title, text and actions. Filled and outlined variants lower it for lists; interactive cards are a single target and get the selected ring.",
    dsx(row("Variants", card() + card("ds-card--filled") + card("ds-card--outlined") + card("", media=True, title="Getting started", text="Install the widget, invite your team, set your hours."), "dg-row__c--grid"),
        row("States", tag(card("ds-card--interactive", title="Interactive", text="Hover raises it, Enter opens it.", actions=False), "interactive", True) + tag(card("ds-card--interactive", extra=' aria-selected="true"', title="Selected", text="Chosen from a set of plans.", actions=False), "selected", True) + tag(card("", extra=' aria-disabled="true"', title="Disabled", text="Not available on this plan.", actions=False), "disabled", True))),
    "4 variants · 3 states")

def tip(label, mod="", bubble="Assign to me", title=None):
    b = (f'<span class="ds-tooltip__title">{esc(title)}</span>' if title else "") + esc(bubble)
    return f'<span class="ds-tooltip {mod}"><button type="button" class="ds-btn ds-btn--secondary ds-btn--sm">{esc(label)}</button><span class="ds-tooltip__bubble" role="tooltip">{b}</span></span>'

TOOLTIP = item("Tooltip", "Names an icon or explains a disabled control. Shown here open; on the product it appears on hover and on keyboard focus, never on tap alone.",
    dsx(row("Placement", f'<div class="dg-tipwrap">{tip("Top")}{tip("Bottom", "ds-tooltip--bottom")}{tip("Left", "ds-tooltip--left")}{tip("Right", "ds-tooltip--right")}</div>', "dg-row__c--col"),
        row("Variants", f'<div class="dg-tipwrap">{tip("Light", "ds-tooltip--light")}{tip("With title", "", "Reassigns the chat and notifies the operator.", "Assign")}</div>', "dg-row__c--col")),
    "4 placements · 2 styles")

PRESENCE = item("Operator status", "What the team sees in the top bar and what the routing engine reads. Four states, one dot colour each, shared with the avatar.",
    dsx(row("Variants", '<button type="button" class="ds-presence" data-presence="available">Available</button><button type="button" class="ds-presence" data-presence="busy">Busy</button><button type="button" class="ds-presence" data-presence="away">Away</button><button type="button" class="ds-presence" data-presence="call">On a call</button>'),
        row("In a menu", '<div class="dg-stack" style="width:220px"><button type="button" class="ds-presence ds-presence--menu" data-presence="available">Available</button><button type="button" class="ds-presence ds-presence--menu" data-presence="busy">Busy</button><button type="button" class="ds-presence ds-presence--menu" data-presence="away">Away</button></div>')),
    "4 states · 2 layouts")

DISPLAY = group(BADGE, AVATAR, CARD, TOOLTIP, PRESENCE)

# ---------------------------------------------------------------- 05 · feedback
def alert(mod, icon, title, text=None):
    return f'<div class="ds-alert {mod}" role="status">{ico(icon)}<div class="ds-alert__body"><div class="ds-alert__title">{esc(title)}</div>' + (f'<div class="ds-alert__text">{esc(text)}</div>' if text else "") + "</div></div>"

ALERT = item("Alert", "Stays on the page until the condition changes. Tinted for information inside a view; solid for the one banner at the top of the app.",
    dsx(row("Tinted", alert("", "info", "Business hours start at 9:00", "Visitors outside these hours see the offline form.") + alert("ds-alert--success", "check", "Widget installed", "The first visitor will appear here within a minute.")
            + alert("ds-alert--warning", "warn", "Two operators are offline", "Chats will wait longer than usual.") + alert("ds-alert--danger", "warn", "Payment failed", "Update the card to keep chat running after 14 December.") + alert("ds-alert--neutral", "info", "Sample data", "These numbers are examples."), "dg-row__c--grid"),
        row("Solid", alert("ds-alert--solid", "info", "New version available") + alert("ds-alert--solid ds-alert--success", "check", "Saved") + alert("ds-alert--solid ds-alert--warning", "warn", "Trial ends in 3 days") + alert("ds-alert--solid ds-alert--danger", "warn", "Connection lost") + alert("ds-alert--solid ds-alert--neutral", "info", "Read-only mode"), "dg-row__c--grid")),
    "5 tones · 2 styles")

def sysmsg(text, mod="", icon="info"): return f'<div class="ds-sysmsg {mod}"><span class="ds-sysmsg__pill">{ico(icon)}{esc(text)}</span></div>'
SYSMSG = item("System message", "A line in the transcript that nobody typed: who joined, what was transferred, when it ended. Centred, quiet, and never confused with a bubble.",
    dsx(row("Variants", f'<div class="dg-stack">{sysmsg("Priya joined the chat")}{sysmsg("Chat rated 5 stars", "ds-sysmsg--success", "check")}{sysmsg("Visitor left the page", "ds-sysmsg--danger", "x")}</div>', "dg-row__c--col"),
        row("Typing", '<div class="ds-typing" aria-label="Priya is typing"><i></i><i></i><i></i></div>')),
    "3 tones · typing indicator")

SPINNER = item("Spinner", "Only inside the thing that is loading: a button that is saving, a list that is fetching. Never as a full-page state.",
    dsx(row("Variants", tag('<span class="ds-spinner" role="status" aria-label="Loading"></span>', "alone") + tag(f'<button type="button" class="ds-btn ds-btn--secondary" aria-busy="true"><span class="ds-spinner"></span>Loading visitors</button>', "in a button"))),
    "1 size")

FEEDBACK = group(ALERT, SYSMSG, SPINNER)

# ---------------------------------------------------------------- 06 · navigation
def tabs(mod=""):
    return (f'<div class="ds-tabs {mod}" role="tablist"><button type="button" class="ds-tab" role="tab" aria-selected="true">All 26</button><button type="button" class="ds-tab" role="tab" aria-selected="false">Inputs</button>'
            '<button type="button" class="ds-tab" role="tab" aria-selected="false">Actions</button><button type="button" class="ds-tab" role="tab" aria-selected="false" disabled>Archived</button></div>')
TABS = item("Tabs", "Underlined tabs switch sections of a page; pill tabs switch views of the same data. One is always selected, so the content below never goes blank.",
    dsx(row("Underline", tabs()), row("Pill", tabs("ds-tabs--pill"))), "2 styles · disabled state")

TOPBAR = item("Top bar", "Brand, sections and the operator's own controls. On mobile the links move to the bottom navigation and the bar keeps only the brand and actions.",
    dsx(row("Default", f'<div class="ds-topbar"><span class="ds-topbar__brand">SalesIQ</span><nav class="ds-topbar__links" aria-label="Sections"><a class="ds-topbar__link" href="#" aria-current="page">Chats</a><a class="ds-topbar__link" href="#">Visitors</a><a class="ds-topbar__link" href="#">Bots</a><a class="ds-topbar__link" href="#">Reports</a></nav>'
                      f'<div class="ds-topbar__actions"><button type="button" class="ds-presence" data-presence="available">Available</button><button type="button" class="ds-icon-btn" aria-label="Notifications">{ico("bell")}</button>{avatar("GK", "ds-avatar--sm", "online")}</div></div>', "dg-row__c--col"),
        row("Elevated", f'<div class="ds-topbar ds-topbar--elevated"><span class="ds-topbar__brand">SalesIQ</span><label class="ds-field ds-field--sm ds-topbar__search"><span class="ds-field__control">{ico("search")}<input type="text" placeholder="Search" aria-label="Search" /></span></label><div class="ds-topbar__actions">{btn("New chat", "ds-btn--primary ds-btn--sm", icon="plus")}</div></div>', "dg-row__c--col")),
    "2 variants")

def bnav(label, icon, cur=False, badge_=None):
    return f'<a class="ds-bottomnav__item" href="#"{" aria-current=\"page\"" if cur else ""}>{ico(icon)}{esc(label)}' + (f'<span class="ds-bottomnav__badge">{badge_}</span>' if badge_ is not None else "") + "</a>"
BOTTOMNAV = item("Bottom navigation", "The mobile SDK's primary navigation: four destinations, icons with labels, a count where something is waiting. Shown in flow here; fixed to the bottom in the app.",
    dsx(row("Default", f'<nav class="ds-bottomnav" aria-label="Primary">{bnav("Chats", "chat", True, 3)}{bnav("Visitors", "user")}{bnav("Bots", "branch")}{bnav("Settings", "sliders", badge_="")}</nav>', "dg-row__c--col")),
    "1 variant · current and badge states")

NAVIGATION = group(TABS, TOPBAR, BOTTOMNAV)

# ---------------------------------------------------------------- 07 · chat & console
def msg(text, mod, who=None, meta_="", status=None, extra=""):
    av = avatar(who, "ds-avatar--sm") if who else ""
    st = f' data-status="{status}"' if status else ""
    return f'<div class="ds-msg {mod}">{av}<div class="ds-msg__body"><div class="ds-msg__bubble">{text}{extra}</div><div class="ds-msg__meta"{st}>{meta_}</div></div></div>'

MSG = item("Chat message", "Incoming on the left with the sender, outgoing on the right in brand. Bot replies are tinted so a visitor always knows who is talking; notes are for the team only.",
    dsx(row("Variants", '<div class="dg-msgs">' + msg("Hi, I ordered on Monday and nothing has shipped yet.", "ds-msg--in", "RJ", "Rahul · 10:42") + msg("Sorry about that. Let me check the order for you.", "ds-msg--out", meta_="10:43 · Read", status="read")
            + msg("I found it. Order 48213 ships today and you will get a tracking link by email.", "ds-msg--bot", "AI", "SalesIQ bot · 10:43", extra='<a class="ds-msg__link" href="#">Track order 48213</a>') + msg("Customer is a repeat buyer, offer the 10% code if they ask.", "ds-msg--note", "PS", "Private note · Priya") + "</div>", "dg-row__c--col"),
        row("States", '<div class="dg-msgs">' + msg(f'<span class="ds-msg__file">{ico("file")}<span>invoice-48213.pdf<small>184 KB</small></span></span>', "ds-msg--out", meta_="10:44 · Sent") + msg("Can you resend the invoice?", "ds-msg--out", meta_="Not sent · Tap to retry", status="failed") + "</div>", "dg-row__c--col")),
    "4 variants · 3 delivery states")

def convo(name, preview, time_, mod="", count=None, who="RJ", status=None, extra=""):
    c = f'<span class="ds-convo__count">{count}</span>' if count else ""
    return (f'<a class="ds-convo {mod}" href="#"{extra}>{avatar(who, "ds-avatar--sm", status)}<div class="ds-convo__main"><div class="ds-convo__top"><span class="ds-convo__name">{esc(name)}</span><span class="ds-convo__time">{esc(time_)}</span></div>'
            f'<div class="ds-convo__bottom"><span class="ds-convo__preview">{esc(preview)}</span>{c}</div></div></a>')
CONVO = item("Conversation item", "One row of the inbox. Unread turns the preview dark and adds the count; the selected row carries a brand bar so the operator never loses their place in a long list.",
    dsx(row("States", '<div class="dg-stack">' + convo("Rahul Jain", "Sorry about that. Let me check the order for you.", "10:43", who="RJ", status="online") + convo("Meera L", "Is the annual plan billed in INR?", "10:40", "ds-convo--unread", 2, "ML", "online")
            + convo("Anita K", "Thanks, that solved it.", "Yesterday", "", None, "AK", "away", ' aria-selected="true"') + convo("Visitor 2031", "Chat ended · rated 4 stars", "Mon", "ds-convo--closed", None, "V") + "</div>", "dg-row__c--col")),
    "4 states")

def visitor(name, init, page, time_, badge_, mod="", extra="", status="online"):
    return (f'<div class="ds-visitor {mod}"{extra}><div class="ds-visitor__who">{avatar(init, "ds-avatar--sm", status)}<span>{esc(name)}</span></div><span class="ds-visitor__page">{esc(page)}</span>'
            f'<span class="ds-visitor__time">{esc(time_)}</span>{badge_}<button type="button" class="ds-btn ds-btn--secondary ds-btn--sm">Chat</button></div>')
VISITOR = item("Visitor row", "Who is on the site right now, on what page, for how long. Narrow platforms keep the name, the status and the action; the page and time move into the detail view.",
    dsx(row("States", '<div class="dg-stack" style="gap:0">' + visitor("Rahul Jain", "RJ", "/pricing", "4 min", badge("Returning", "ds-badge--brand")) + visitor("Meera L", "ML", "/docs/sdk/android", "12 min", badge("In chat", "ds-badge--success"), extra=' aria-selected="true"')
            + visitor("Visitor 2044", "V", "/", "0 min", badge("New", "ds-badge--info"), status="away") + visitor("Anita K", "AK", "/blog/why-chat", "left 2 min ago", badge("Left"), "ds-visitor--left", status="offline") + "</div>", "dg-row__c--col")),
    "3 states · 3 platform layouts")

CHAT = group(MSG, CONVO, VISITOR)

# ---------------------------------------------------------------- 08 · flow builder
def node(title, body, icon="chat", mod="", tone=None, err=None, extra=""):
    t = f' data-tone="{tone}"' if tone else ""
    e = f'<div class="ds-node__err">{ico("warn")}{esc(err)}</div>' if err else ""
    return f'<div class="ds-node {mod}"{t}{extra}><div class="ds-node__head"><span class="ds-node__icon">{ico(icon)}</span><span class="ds-node__title">{esc(title)}</span></div><div class="ds-node__body">{esc(body)}</div>{e}</div>'

NODE = item("Bot node", "One step of a bot flow. The icon tone says what kind of step it is; ports top and bottom connect it; an error band shows what the builder has to fix before publishing.",
    dsx(row("Tones", f'<div class="dg-stage dg-stage--flow dg-stage--row">{node("Visitor arrives", "Trigger: any page under /pricing", "bolt", "ds-node--start", "success")}{node("Ask for email", "Message: “Where should we send the quote?”", "chat")}'
                      f'{node("Is it a work email?", "Condition: domain is not a free provider", "branch", "", "info")}{node("Hand over", "Transfer to the Sales department", "user", "ds-node--end", "warning")}</div>', "dg-row__c--col"),
        row("States", f'<div class="dg-stage dg-stage--flow dg-stage--row">{node("Selected", "Settings open on the right", "chat", extra=" aria-selected=\"true\"")}{node("Needs a fix", "Message: (empty)", "chat", "ds-node--error", "danger", "Add a message before publishing")}</div>', "dg-row__c--col"),
        row("Blocks", f'<div class="dg-stage--row"><div class="ds-block">{ico("chat")}<span>Message<small>Send text, images or cards</small></span></div><div class="ds-block">{ico("branch")}<span>Condition<small>Branch on a visitor field</small></span></div><div class="ds-block">{ico("user")}<span>Transfer<small>Hand over to a department</small></span></div></div>', "dg-row__c--col")),
    "5 tones · 3 states · block palette")

FLOW = group(NODE)

# ---------------------------------------------------------------- 09 · overlay
def dialog(title, text, actions, icon=None):
    i = f'<span class="ds-dialog__icon">{ico(icon)}</span>' if icon else ""
    return (f'<div class="ds-dialog" role="dialog" aria-labelledby="dlg-{re.sub(r"[^a-z]+", "-", title.lower())}"><div class="ds-dialog__inner"><div class="ds-dialog__head">{i}<button type="button" class="ds-icon-btn ds-icon-btn--sm" aria-label="Close">{ico("x")}</button></div>'
            f'<h4 class="ds-dialog__title" id="dlg-{re.sub(r"[^a-z]+", "-", title.lower())}">{esc(title)}</h4><p class="ds-dialog__text">{esc(text)}</p><div class="ds-dialog__actions">{actions}</div></div></div>')

DIALOG = item("Dialog", "For a decision that cannot wait. Two actions at most, the safe one on the left. On mobile it becomes a bottom sheet and the actions stack, primary on top.",
    dsx(row("Variants", f'<div class="dg-stage dg-stage--scrim dg-stage--row">{dialog("Delete this department?", "Open chats will be routed to Support. This cannot be undone.", btn("Cancel", "ds-btn--secondary") + btn("Delete", "ds-btn--danger"))}'
                        f'{dialog("Widget published", "Visitors on zylker.com now see the new welcome message.", btn("Done", "ds-btn--primary"), "check")}</div>', "dg-row__c--col")),
    "2 variants · bottom sheet on mobile")

OVERLAY = group(DIALOG)

# ---------------------------------------------------------------- the component list, counted
GROUPS = [
    ("01 / Foundations", "Tokens first.", "Primitives hold the values, semantic tokens give them a role, components only read roles. Click any token to copy its name.", FOUNDATIONS, None),
    ("02 / Actions", "Four ways to act.", "Buttons, icon buttons, quick replies and the launcher that every visitor sees.", ACTIONS, [BUTTON, ICON_BTN, CHIP, LAUNCHER]),
    ("03 / Inputs", "Forms that explain themselves.", "Label, control, hint. Validation changes the border and the hint, never the layout.", INPUTS, [INPUT, CHECK, SWITCH, COMPOSER, RATING]),
    ("04 / Display", "Status at a glance.", "Badges, avatars, cards, tooltips and the operator's own status, all on the same status tokens.", DISPLAY, [BADGE, AVATAR, CARD, TOOLTIP, PRESENCE]),
    ("05 / Feedback", "Quiet until it matters.", "Alerts stay while the condition lasts, system messages mark the transcript, spinners live inside what is loading.", FEEDBACK, [ALERT, SYSMSG, SPINNER]),
    ("06 / Navigation", "Sections, views, destinations.", "Tabs inside a page, the top bar across the app, the bottom bar on a phone.", NAVIGATION, [TABS, TOPBAR, BOTTOMNAV]),
    ("07 / Chat and console", "The conversation itself.", "Messages, the inbox row and the live visitor list: the three places an operator spends the day.", CHAT, [MSG, CONVO, VISITOR]),
    ("08 / Flow builder", "A bot, one step at a time.", "Nodes with ports and tones, blocks to drag in, errors shown where they have to be fixed.", FLOW, [NODE]),
    ("09 / Overlay", "Decisions that cannot wait.", "The dialog, and how it becomes a bottom sheet on a phone.", OVERLAY, [DIALOG]),
]
COMPONENT_COUNT = sum(len(g[4]) for g in GROUPS if g[4])
INDEX = [(f"part-{i + 1:02d}", num.split("/", 1)[1].strip()) for i, (num, *_rest) in enumerate(GROUPS)]

def bar():
    links = "".join(f'<a href="#{pid}">{esc(label)}</a>' for pid, label in INDEX) + "<!--dg-studio-index-->"
    theme = f'<div class="dg-seg" role="group" aria-label="Theme"><button type="button" data-dg="theme" data-v="light" aria-pressed="true">{ico("sun", "ico")}Light</button><button type="button" data-dg="theme" data-v="dark" aria-pressed="false">{ico("moon", "ico")}Dark</button></div>'
    plat = (f'<div class="dg-seg dg-seg--platform" role="group" aria-label="Platform"><button type="button" data-dg="platform" data-v="desktop" aria-pressed="true" aria-label="Desktop" title="Desktop">{ico("desktop", "ico")}<span>Desktop</span></button>'
            f'<button type="button" data-dg="platform" data-v="tablet" aria-pressed="false" aria-label="Tablet" title="Tablet">{ico("tablet", "ico")}<span>Tablet</span></button><button type="button" data-dg="platform" data-v="mobile" aria-pressed="false" aria-label="Mobile" title="Mobile">{ico("mobile", "ico")}<span>Mobile</span></button></div>')
    return f'<div class="dg dg-bar"><nav class="dg-index" aria-label="Sections">{links}</nav><div class="dg-ctrl">{theme}{plat}</div></div>'

def dg_sec(num, title, sub, body):
    return sec(num, title, sub, body, head_mod="c2-sec__head--right").replace('class="c2-sec cs-section"', 'class="c2-sec cs-section dg"', 1)

# UI Gallery: the separate product with many styles per component (github.com/ganeshkumarB/Component-gallery)
UG = dict(url="https://ganeshkumarb.github.io/Component-gallery/", styles="360+", components="18")
UG_CTA = ('<div class="cs-section dg dg-cta"><div class="c2-cta dsy2-cta"><div><h3>One system is one answer. UI Gallery has ' + UG["styles"] + '.</h3>'
          '<p>A separate product: ' + UG["styles"] + ' copy-paste styles across ' + UG["components"] + ' components, in plain HTML and CSS, light and dark, accessible by default.</p></div>'
          '<a class="c2-cta__btn" href="' + UG["url"] + '" rel="noopener">Open UI Gallery <span class="c2-cta__ico" aria-hidden="true">' + ICON["arrow"] + '</span></a></div></div>')

SECTIONS = [bar()] + [dg_sec(num, title, sub, body) for num, title, sub, body, _ in GROUPS] + [UG_CTA]

# ---------------------------------------------------------------- 10 · this site (Studio only; rendered by tools/s/build_s_pages.py)
S_LIGHT = dict(re.findall(r"--([\w-]+):\s*([^;]+);", block(SHELL, ":root"))) if SHELL else {}
S_DARK = dict(re.findall(r"--([\w-]+):\s*([^;]+);", block(SHELL, ':root[data-theme="dark"]'))) if SHELL else {}
S_COLOURS = [("bg", "Page"), ("card", "Card"), ("plate", "Plate"), ("soft", "Soft fill"), ("line", "Line"), ("dim", "Dim line"), ("ink", "Ink"), ("body", "Body text"), ("muted", "Muted text"),
             ("acc", "Accent"), ("acc-soft", "Accent tint"), ("sun", "Sunny's yellow"), ("red", "Red"), ("now", "Footer band"), ("now-ink", "Footer text")]

def s_swatches():
    out = []
    for k, name in S_COLOURS:
        l, d = S_LIGHT.get(k, ""), S_DARK.get(k, S_LIGHT.get(k, ""))
        out.append(copybtn(k, f'<i style="--c:var(--{k})"></i><span>{esc(name)} · --{k}</span><small>{esc(l[:9])} · {esc(d[:9])}</small>', ""))
    return '<div class="dg-sem">' + "".join(out) + "</div>"

S_TYPE = [("Display", "dsp", "From visual craft to design systems."), ("Section head", "h2s", "Tokens first."), ("Title · 24", "t24", "Say hello"), ("Card title · 20", "t20", "Design system"),
          ("Lead · 18", "t18", "Every word on this page is the live site's copy."), ("Body · 16", "t16", "Reuse the existing design system and conventions before introducing anything new."),
          ("Small · 14", "t14", "Replies within a day"), ("Label · 12 mono", "t12", "01 / Foundations")]

def s_type():
    return '<div class="dg-type">' + "".join(f'<div class="dg-type__r"><span>{esc(n)}</span><span class="{c}">{esc(t)}</span><span class="dg-type__v" data-ft>–</span></div>' for n, c, t in S_TYPE) + "</div>"

def s_rhythm():
    items = [("Section padding", "sec-y", "32 → 48 → 80", "between"), ("Head to content", "head-gap", "24 → 40", ""), ("Groups inside", "group", "40 → 56", "")]
    return '<div class="dg-rhythm">' + "".join(f'<div><i data-probe="--{k}"></i>{esc(n)} · --{k}<b data-pv="{f}">{v}</b></div>' for n, k, v, f in items) + "</div>"

def s_scales():
    radii = [("Focus", "8px"), ("Skip link", "10px"), ("Note", "18px"), ("Card", "22px"), ("Plate", "28px"), ("Pill", "999px")]
    r = '<div class="dg-scale">' + "".join(f'<button type="button" data-copy="{v}" aria-label="Copy {v}"><b style="--r:{v}"></b>{esc(n)}<small>{v}</small></button>' for n, v in radii) + "</div>"
    s = f'<div class="dg-scale"><button type="button" data-copy="--sh" aria-label="Copy --sh"><u style="--s:var(--sh)"></u>--sh<small>ring · lift · drop</small></button></div>'
    m = (f'<div class="dg-motion"><button type="button" class="dg-motion__b"><span class="dg-motion__d" style="--t:.45s"></span>--ease · .45s<small>cubic-bezier(.22, 1, .36, 1) · click to play</small></button>'
         f'<span class="dg-tag dg-tag--col"><span class="dg-focus">Focus ring</span><small>2px accent, 3px offset, on :focus-visible</small></span></div>')
    return row("Radius", r) + row("Shadow", s) + row("Motion", m, "dg-row__c--col")

ARROW_S = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
ICO16 = lambda d: f'<svg class="ico" viewBox="0 0 16 16" aria-hidden="true">{d}</svg>'

def s_plate(*rows, dots=False):
    return f'<div class="dg-spec{" dg-spec--dots" if dots else ""}"><div class="dg-plate">' + "".join(rows) + "</div></div>"

S_TOKENS = group(
    item("Colour", "Warm neutrals, one blue, Sunny's yellow as the brand dot. Day and night are the same fifteen names; the footer band inverts them. Click a token to copy its name.",
         s_plate(row("Tokens", s_swatches(), "dg-row__c--col")), f"{len(S_COLOURS)} tokens · 2 themes"),
    item("Type", "Inter for everything, Space Grotesk only for big numbers, JetBrains Mono for labels. Six sizes plus two fluid display steps; the values on the right are measured on this page.",
         s_plate(row("Scale", s_type(), "dg-row__c--col")), f"{len(S_TYPE)} styles"),
    item("Rhythm, radius and motion", "Spacing is fluid: 64 px between sections on a phone, 160 on a wide screen, with no breakpoint steps. The bars below are the live values at this window width. One easing curve for everything that moves; nothing moves under reduced motion.",
         s_plate(row("Spacing", s_rhythm(), "dg-row__c--col"), s_scales())),
)

PILL_ICO = ICO16('<path d="M3 8h10M9 4l4 4-4 4"/>')
S_COMPONENTS = group(
    item("Pill", "The site's only button. Ink for the one action, light for the rest; the arrow nudges on hover and the whole pill lifts.",
         s_plate(row("Variants", f'<a class="pill" href="#top">Say hello {PILL_ICO}</a><a class="pill pill--light" href="#top">See the work</a><a class="pill pill--light" href="#top"><span class="mono">Back</span>All work</a>'),
                 row("Nav size", f'<span class="pill nav__cv" style="height:38px;padding:0 16px 0 13px;font-size:14px;gap:8px">{ICO16("<path d=\"M8 2.5v8M4.5 7 8 10.5 11.5 7M3 13.5h10\"/>")}<span>Resume</span></span>')), "2 variants · 2 sizes"),
    item("Eyebrow, kicker and toggle", "Small glass pills that sit on the dotted plates: the eyebrow with its live dot, the kicker that names a page, and the toggle that switches gravity on the home page.",
         s_plate(row("Variants", '<span class="eyebrow"><b>Ganeshkumar B</b><span>Senior Product Designer</span></span><span class="c2-kicker__pill" style="display:inline-flex;align-items:center">Case study 01 / 07</span>'
                                 f'<button type="button" class="tog dg-tog" aria-pressed="false">{ICO16("<path d=\"M8 2v12M4 10l4 4 4-4\"/>")}Gravity</button>'), dots=True), "3 pieces · pressed state"),
    item("Section head", "A mono number with an accent dash, then the headline. The same head opens every section of every page, so a visitor always knows where they are.",
         s_plate(row("Variant", '<div class="dg-sec"><p class="c2-num">04 / Architecture</p><h2 class="c2-h2" style="font-size:34px">Figma to code without the gap.</h2></div>', "dg-row__c--col")), "1 variant"),
    item("Card, note and plate", "White cards with a soft ring and drop; soft notes with an inset line; dotted plates under anything that floats.",
         s_plate(row("Variants", '<div class="dg-card-mini"><b>Design system</b><span>Tokens, 26 components and a Figma-to-code workflow for SalesIQ.</span></div>'
                                 '<div class="dg-note"><span class="lbl">Note</span><p>This work was done under a non-disclosure agreement. Screens are recreated with sample data.</p></div>'), dots=True), "3 surfaces"),
    item("Next card and link", "Every page ends with the next page as one large card. Inline links underline themselves from the left on hover.",
         s_plate(row("Variants", f'<a class="dg-next" href="#top"><span class="mono" style="color:var(--muted)">Next case study</span><b>Zobot</b><i>{ARROW_S}</i></a>'
                                 '<p style="margin:0;font-size:16px;color:var(--body)">Read <a class="c2-link" href="#top">how this site was built</a> or <a class="c2-link" href="#top">the prompts</a>.</p>')), "2 pieces"),
    item("Theme and preferences", "Two round buttons in the nav. The theme button is the real one: it switches this page. The preferences button opens the accessibility panel, shared by both designs.",
         s_plate(row("Live", f'<div class="dg-theme-row"><button type="button" class="theme dg-theme" aria-label="Switch theme">{ICO16("<circle cx=\"8\" cy=\"8\" r=\"3\"/><path d=\"M8 1.5v1.5M8 13v1.5M1.5 8H3M13 8h1.5M3.4 3.4l1 1M11.6 11.6l1 1M3.4 12.6l1-1M11.6 4.4l1-1\"/>")}</button>'
                            f'<button type="button" class="theme dg-prefs" aria-label="Open accessibility and preferences">{ICO16("<circle cx=\"8\" cy=\"8\" r=\"6.3\"/><circle cx=\"8\" cy=\"4.9\" r=\".9\" fill=\"currentColor\" stroke=\"none\"/><path d=\"M4.7 6.8c2.2.6 4.4.6 6.6 0\"/><path d=\"M8 7.2v2.3l-1.4 2.8M8 9.5l1.4 2.8\"/>")}</button>'
                            '<span class="mono" style="color:var(--muted)">Theme · Accessibility &amp; preferences</span></div>')), "2 controls"),
)

STUDIO = [dg_sec("10 / This site", "The system this site runs on.",
                 "A smaller system, same discipline: fifteen colour names, one accent, Inter at eight steps, a fluid rhythm, and a handful of pieces reused on every page.",
                 S_TOKENS + S_COMPONENTS).replace('class="c2-sec cs-section dg"', 'class="c2-sec cs-section dg dg-site"', 1)]
STUDIO_INDEX = '<a href="#part-10">This site</a>'

# ---------------------------------------------------------------- behaviour
JS = r'''<script>
(function () {
  "use strict";
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var root = document.documentElement, content = $(".cs-content"), bar = $(".dg-bar");
  if (!content || !bar) return;
  var live = document.createElement("div"); live.className = "dg-live"; live.setAttribute("role", "status"); live.setAttribute("aria-live", "polite"); document.body.appendChild(live);
  var liveT; function say(t) { live.textContent = t; live.classList.add("on"); clearTimeout(liveT); liveT = setTimeout(function () { live.classList.remove("on"); }, 1800); }

  /* theme and platform: one control for every specimen; the theme starts as the site's and follows it until it is set here */
  var themeSet = false;
  function set(kind, v) {
    content.setAttribute("data-dg" + kind[0], v);
    $$(".dg .dsx", content).forEach(function (d) { d.setAttribute("data-" + kind, v); });
    $$('[data-dg="' + kind + '"]', bar).forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-v") === v)); });
    requestAnimationFrame(measure);
  }
  bar.addEventListener("click", function (e) {
    var b = e.target.closest("[data-dg]"); if (!b) return;
    if (b.getAttribute("data-dg") === "theme") themeSet = true;
    set(b.getAttribute("data-dg"), b.getAttribute("data-v"));
  });
  set("theme", root.dataset.theme === "dark" ? "dark" : "light"); set("platform", "desktop");
  document.addEventListener("pm:theme", function () { if (!themeSet) set("theme", root.dataset.theme === "dark" ? "dark" : "light"); requestAnimationFrame(measure); });

  /* live values: control heights and layout tokens from the system's CSS, type sizes measured on the specimens, the site's rhythm from probes */
  function measure() {
    var probe = $(".dg .dsx", content);
    if (probe) { var cs = getComputedStyle(probe); $$("[data-cv]", content).forEach(function (el) { var v = cs.getPropertyValue(el.getAttribute("data-cv")).trim(); if (v) el.textContent = v; }); }
    $$("[data-ft]", content).forEach(function (el) {
      var s = el.previousElementSibling; if (!s) return; var c = getComputedStyle(s);
      el.textContent = Math.round(parseFloat(c.fontSize)) + " / " + Math.round(parseFloat(c.lineHeight)) + (c.fontWeight !== "400" ? " · " + c.fontWeight : "");
    });
    $$("[data-probe]", content).forEach(function (el) {
      var name = el.getAttribute("data-probe"), p = document.createElement("div"); p.style.cssText = "position:absolute;visibility:hidden;height:var(" + name + ")"; document.body.appendChild(p);
      var h = Math.round(p.offsetHeight); p.remove(); el.style.setProperty("--w", Math.max(8, h * 1.6) + "px");
      var v = el.parentNode.querySelector("[data-pv]"); if (v) v.textContent = h + "px" + (v.getAttribute("data-pv") === "between" ? " a side · " + h * 2 + "px between sections" : "");
    });
  }
  measure(); addEventListener("resize", measure); if (document.fonts) document.fonts.ready.then(measure);

  /* copy a token name */
  content.addEventListener("click", function (e) {
    var b = e.target.closest("[data-copy]"); if (!b) return;
    var t = b.getAttribute("data-copy");
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { say("Copied " + t); }, function () { say(t); }); else say(t);
  });

  /* motion demo */
  content.addEventListener("click", function (e) {
    var b = e.target.closest(".dg-motion__b"); if (!b) return;
    var d = $(".dg-motion__d", b); d.classList.toggle("go");
  });
  $$("[data-indeterminate]", content).forEach(function (i) { i.indeterminate = true; });
  $$(".dg-tog", content).forEach(function (b) { b.addEventListener("click", function () { b.setAttribute("aria-pressed", String(b.getAttribute("aria-pressed") !== "true")); }); });
  $$(".dg-theme", content).forEach(function (b) { b.addEventListener("click", function () { var t = $("#themeBtn, #themeToggle"); if (t) t.click(); }); });
  $$(".dg-prefs", content).forEach(function (b) { b.addEventListener("click", function () { var t = $("#prefsToggle"); if (t) t.click(); }); });

  /* the index: smooth scroll (Lenis when it runs) with the bar's height taken off, and the current section marked */
  var links = $$("a[href^='#']", bar), secs = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); }).filter(Boolean);
  function off() { return -(bar.getBoundingClientRect().height + parseFloat(getComputedStyle(bar).top) + 24); }
  links.forEach(function (a) {
    a.addEventListener("click", function (e) {
      var t = document.getElementById(a.getAttribute("href").slice(1)); if (!t) return; e.preventDefault(); e.stopPropagation();
      if (window.pmLenis) window.pmLenis.scrollTo(t, { offset: off() }); else { var y = t.getBoundingClientRect().top + pageYOffset + off(); scrollTo({ top: y, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); }
      history.replaceState(null, "", a.getAttribute("href"));
    }, true);
  });
  function spy() {
    var line = bar.getBoundingClientRect().bottom + 40, cur = null;
    secs.forEach(function (s) { if (s.getBoundingClientRect().top <= line) cur = s; });
    links.forEach(function (a) { var on = cur && a.getAttribute("href") === "#" + cur.id; if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
    if (cur) { var a = $("[aria-current]", bar); if (a && a.scrollIntoView && bar.querySelector(".dg-index").scrollWidth > bar.querySelector(".dg-index").clientWidth) a.scrollIntoView({ block: "nearest", inline: "center", behavior: "auto" }); }
  }
  addEventListener("scroll", function () { requestAnimationFrame(spy); }, { passive: true }); spy();
})();
</script>'''

PAGE = dict(
    file="design-system.html",
    title="Design system & components · Ganeshkumar B",
    description=f"The SalesIQ design system rendered live from its own CSS: {TOKEN_COUNT} tokens and {COMPONENT_COUNT} components with their variants and states, in light and dark, from desktop to mobile. Plus the smaller system this site runs on.",
    og="assets/og/case-design-system.png",
    kind="info",
    extra_css=f'<link rel="stylesheet" href="ds-system.css?v={VER}" />\n  <link rel="stylesheet" href="assets/css/ds-gallery.css?v={VER}" />',
    nav=nav("design-system.html", parts=True),
    hero=hero("DesignSystem", "Components gallery", "Every component, live.",
              f"The SalesIQ design system from the case study, rendered on this page from its own CSS package: tokens first, then every component with its variants and states, in light and dark, sized for desktop, tablet and mobile. Sample content throughout; nothing here is a product screen.",
              [("Package", "tokens.css · components.css"), ("Tokens", str(TOKEN_COUNT)), ("Components", str(COMPONENT_COUNT)), ("Modes", "Light · Dark · Desktop · Tablet · Mobile")]),
    sections=SECTIONS,
    studio_sections=STUDIO, studio_index=STUDIO_INDEX,
    extra_js=[JS],
    next=dict(label="The case study", title="Design system", href="case-design-system.html"),
    back_label="Back to the site", back_href="index.html",
)
