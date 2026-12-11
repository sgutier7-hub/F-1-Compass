"""F-1 Compass chat: ask F-1 work-rule questions, get cited answers from the documents in the documents folder.

Start it with "Start F-1 Compass" (Mac .command / Windows .bat), or:  python launch.py
"""

from __future__ import annotations

import csv
import os
import re
import time
import uuid
from datetime import datetime
from typing import Any

import streamlit as st

import rag

FOLDER = rag.app_folder()
ICON = FOLDER / "assets" / "icon.svg"
LOGO = FOLDER / "assets" / "logo.svg"

st.set_page_config(page_title="F-1 Compass", page_icon=str(ICON) if ICON.exists() else ":material/explore:",
                   layout="centered")
if LOGO.exists() and ICON.exists():
    st.logo(str(LOGO), icon_image=str(ICON), size="large")

CURSOR = ":primary[▍]"
Message = dict[str, Any]
BOT_AVATAR = str(ICON) if ICON.exists() else ":material/explore:"
USER_AVATAR = ":material/person:"

# Start-screen cards: (icon, short title, full question). Questions come from the team's test set.
SUGGESTIONS = [
    (":material/compare_arrows:", "CPT vs OPT", "What is the difference between CPT and OPT?"),
    (":material/work:", "Job related to my major", "Does my post-graduation job have to be related to my major?"),
    (":material/event:", "When to apply for OPT", "What is the earliest and latest time I can apply for post-completion OPT?"),
    (":material/timer:", "Unemployment days", "How many days of unemployment are allowed during initial OPT and the STEM OPT extension?"),
    (":material/schedule:", "On-campus hours", "How many hours per week can I work on campus during the semester versus summer break?"),
    (":material/science:", "STEM OPT extension", "Who qualifies for the 24-month STEM OPT extension?"),
]


# ------------------------------------------------------------------ the OpenAI key
def secret_key() -> str:
    """On Streamlit Community Cloud the key lives in the app's Secrets settings."""
    try:
        return str(st.secrets.get("OPENAI_API_KEY", ""))
    except Exception:  # no secrets file: running on a computer
        return ""


if not os.environ.get("OPENAI_API_KEY") and secret_key():
    os.environ["OPENAI_API_KEY"] = secret_key()

if not rag.load_api_key(FOLDER):
    st.space("large")
    if ICON.exists():
        st.image(str(ICON), width=56)
    st.title("Welcome to F-1 Compass", anchor=False)
    st.markdown(":gray[F-1 Compass needs an OpenAI API key to answer questions. Paste it once; "
                "you won't be asked again on this computer.]")
    with st.form("api_key"):
        key = st.text_input("OpenAI API key", type="password", placeholder="sk-...")
        remember = st.checkbox("Remember it on this computer (saved to a .env file in this folder)", value=True)
        if st.form_submit_button("Start", icon=":material/arrow_forward:", type="primary"):
            if key.strip().startswith("sk-"):
                os.environ["OPENAI_API_KEY"] = key.strip()
                if remember:
                    rag.save_api_key(FOLDER, key)
                st.rerun()
            st.error("That doesn't look like an OpenAI key. It should start with sk-.", icon=":material/error:")
    st.caption("Get a key at platform.openai.com → API keys.")
    st.stop()


def forget_key() -> None:
    os.environ.pop("OPENAI_API_KEY", None)
    (FOLDER / ".env").unlink(missing_ok=True)
    load_compass.clear()


# ------------------------------------------------------------------ the pipeline (loaded once)
@st.cache_resource(show_spinner="Reading the F-1 documents. The first time, or after you add a document, "
                                "this takes up to a minute...", max_entries=1)
def load_compass(fingerprint: str) -> rag.Compass:
    # The fingerprint is the documents' names and sizes, so adding or replacing one reloads on refresh.
    return rag.Compass(FOLDER)


try:
    compass = load_compass(rag.pdf_fingerprint(FOLDER))
except Exception as err:  # noqa: BLE001 - show every startup problem in plain words
    name = type(err).__name__
    if name == "AuthenticationError":
        st.error("OpenAI didn't accept the API key. Enter a different one.", icon=":material/key_off:")
        st.button("Enter a different key", on_click=forget_key, type="primary")
    elif name in ("APIConnectionError", "APITimeoutError"):
        st.error("Couldn't reach OpenAI. Check the internet connection, then refresh this page.", icon=":material/wifi_off:")
    elif name in ("RateLimitError", "PermissionDeniedError"):
        st.error(f"OpenAI refused the request: {err}. The key's account may be out of credit.", icon=":material/error:")
    else:
        st.error(f"**F-1 Compass can't start**\n\n{err}", icon=":material/error:")
    with st.expander("Details for whoever is helping you"):
        st.exception(err)
    st.stop()


# ------------------------------------------------------------------ chat state
def new_id() -> str:
    return uuid.uuid4().hex[:8]


def chats() -> dict[str, list[Message]]:
    conversations: dict[str, list[Message]] = st.session_state.setdefault("chats", {})
    return conversations


def chat_id() -> str:
    open_id: str = st.session_state.setdefault("chat_id", new_id())
    return open_id


def messages() -> list[Message]:
    return chats().setdefault(chat_id(), [])


def chat_title(history: list[Message], width: int = 48) -> str:
    import textwrap
    return textwrap.shorten(str(history[0]["content"]), width=width, placeholder="…")


def new_chat() -> None:
    if messages():
        st.session_state.chat_id = new_id()


def open_chat(target: str) -> None:
    st.session_state.chat_id = target


def retry() -> None:
    st.session_state.retry = True


def ask(question: str) -> None:
    st.session_state.pending_prompt = question


def save_feedback(message: Message) -> None:
    """Each thumbs rating is added to chat_feedback.csv, for the team's answer review."""
    rating = st.session_state.get(f"feedback_{message['id']}")
    if rating is None:
        return
    path = FOLDER / "chat_feedback.csv"
    try:
        new_file = not path.exists()
        with path.open("a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(["time", "question", "searched_as", "answer", "rating", "top_similarity", "sources"])
            writer.writerow([datetime.now().isoformat(timespec="seconds"), message["question"], message["searched_as"],
                             message["answer"], "up" if rating == 1 else "down", message["hits"][0]["similarity"],
                             "; ".join(f"[{h['rank']}] {h['title']}" for h in message["hits"])])
        st.toast("Thanks, your rating was saved.", icon=":material/thumb_up:")
    except OSError:
        st.toast("Thanks for the rating.", icon=":material/thumb_up:")


def thought_for(seconds: int) -> str:
    return f"Thought for {seconds} second{'s' if seconds != 1 else ''}"


# ------------------------------------------------------------------ rendering
def source_link(h: dict) -> str:
    return f"[{h['title']}]({h['url']})" if h["url"] else h["title"]


def source_line(h: dict) -> str:
    extra = ", ".join(x for x in (h["agency"], f"as of {h['date']}" if h["date"] else "") if x)
    return source_link(h) + (f", {extra}" if extra else "")


CITE_RUN_RE = re.compile(r"\s*(?:\[\d+\])+")


def linked(message: Message) -> str:
    """Citations like [1][3] become links to the source page, labeled by site: [uscis](url)."""
    by_rank = {h["rank"]: h for h in message["hits"]}

    def chips(run: re.Match) -> str:
        seen: dict[str, str] = {}
        for n in rag.CITE_RE.findall(run[0]):
            if h := by_rank.get(int(n)):
                label = rag.short_name(h["url"], h["agency"])
                seen.setdefault(h["url"] or h["title"], f"[{label}]({h['url']})" if h["url"] else f"({label})")
        return " " + " ".join(seen.values()) if seen else run[0]

    return CITE_RUN_RE.sub(chips, message["answer"])


def cited_sources(message: Message) -> list[tuple[list[int], dict]]:
    """The cited passages, grouped by source document."""
    cited = {int(n) for n in rag.CITE_RE.findall(message["answer"])}
    groups: dict[str, tuple[list[int], dict]] = {}
    for h in message["hits"]:
        if h["rank"] in cited:
            groups.setdefault(h["file"], ([], h))[0].append(h["rank"])
    return list(groups.values())


def sources_markdown(message: Message) -> str:
    return "\n".join(f"- {source_line(h)}" for _, h in cited_sources(message)) or "- none cited"


def transcript(history: list[Message]) -> str:
    parts = []
    for m in history:
        if m["role"] == "user":
            parts.append(f"**You:** {m['content']}")
        else:
            parts.append(f"**F-1 Compass:**\n\n{linked(m)}\n\n**Sources:**\n\n{sources_markdown(m)}\n\n_{rag.DISCLAIMER}_")
    return "\n\n".join(parts)


def hits_markdown(hits: list[dict]) -> str:
    return "\n".join(f"- **[{h['rank']}]** {source_link(h)} :gray[({h['similarity']:.2f} match)]" for h in hits)


SECTION_RE = re.compile(r"\*\*\s*(Last change|Next step)\s*:?\s*\*\*\s*:?\s*", re.I)
POLICY_RE = re.compile(r"^\s*\*\*\s*Policy\s*:?\s*\*\*\s*:?\s*", re.I)


def render_answer(message: Message) -> None:
    """The answer in three parts: the policy (main text), then "Last change" and "Next step" as cards.
    Falls back to plain text if the model didn't use the format (for example, a refusal)."""
    text = linked(message)
    parts = SECTION_RE.split(text)
    if len(parts) == 1:
        st.markdown(text)
        return
    sections = {parts[i].strip().lower(): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
    st.markdown(":blue-badge[:material/policy: Policy]")
    st.markdown(POLICY_RE.sub("", parts[0]).strip())
    cards = [(":material/history:", "Last change", sections.get("last change")),
             (":material/arrow_circle_right:", "Next step", sections.get("next step"))]
    cards = [c for c in cards if c[2]]
    for col, (icon, title, body) in zip(st.columns(len(cards)) if cards else [], cards):
        with col, st.container(border=True, height="stretch"):
            st.markdown(f"**{icon} {title}**")
            st.markdown(body)


def render_sources(message: Message, groups: list[tuple[list[int], dict]]) -> None:
    st.caption(":material/library_books: **SOURCES**")
    per_row = 2
    for start in range(0, len(groups), per_row):
        row = groups[start:start + per_row]
        for col, (_, h) in zip(st.columns(per_row), row):
            with col, st.container(border=True, height="stretch", gap="xsmall"):
                st.markdown(f"**{source_link(h)}**")
                meta = " · ".join(x for x in (h["agency"], f"as of {h['date']}" if h["date"] else "") if x)
                if meta:
                    st.caption(meta)
                if h["notice"]:
                    st.badge("Not in effect", icon=":material/block:", color="red")
    with st.expander("Passages used", icon=":material/format_quote:"):
        hits = message["hits"]
        for ranks, h in groups:
            st.markdown(f"**{source_link(h)}**")
            for n in ranks:
                st.caption(next(x["text"] for x in hits if x["rank"] == n))


def render_steps(message: Message) -> None:
    with st.status(thought_for(message["seconds"]), type="compact", state="complete"):
        for step in message["steps"]:
            with st.status(step["label"], type="step", state="complete"):
                st.markdown(step["detail"])


def render_details(message: Message) -> None:
    """Under every answer: warnings, Sources, the passages, the disclaimer, and feedback."""
    checks, hits = message["checks"], message["hits"]
    groups = [] if checks["declined"] else cited_sources(message)
    if checks["declined"]:
        st.caption(":material/info: This isn't covered by the F-1 Compass documents, or it's something I can't do "
                   "for you. Your DSO or international student office can help.")
    elif hits[0]["similarity"] < rag.LOW_MATCH:
        st.caption(f":orange-badge[:material/warning: Weak match] The closest passage scored "
                   f"{hits[0]['similarity']:.2f}. Check the sources before relying on this answer.")
    for _, h in groups:
        if h["notice"]:
            st.warning(f"**{h['title']}:** {h['notice']}", icon=":material/gavel:")
    if checks["asks_personal_info"]:
        st.warning("This answer asked for personal details. Please don't share them.", icon=":material/privacy_tip:")

    if groups:
        render_sources(message, groups)

    st.caption(f":material/info: {rag.DISCLAIMER}")
    with st.container(horizontal=True, vertical_alignment="center", gap="small"):
        st.caption("Was this helpful?", width="content")
        st.feedback("thumbs", key=f"feedback_{message['id']}", persist_state="session",
                    on_change=save_feedback, args=(message,))


def render_assistant(message: Message) -> None:
    with st.chat_message("assistant", avatar=BOT_AVATAR):
        render_steps(message)
        render_answer(message)
        render_details(message)


# ------------------------------------------------------------------ answering
def respond(prompt: str, history: list[Message]) -> Message:
    """Understand -> search -> stream the answer, showing each step while it runs."""
    started = time.monotonic()
    steps: list[dict[str, str]] = []
    with st.chat_message("assistant", avatar=BOT_AVATAR):
        thinking = st.status(":shimmer[Thinking]", type="compact", expanded=True)
        earlier = [(m["role"], m["content"] if m["role"] == "user" else m["answer"]) for m in history]
        searched_as = prompt
        if earlier:
            step = thinking.status(":shimmer[Reading the conversation]", type="step", expanded=True)
            searched_as = compass.condense(prompt, earlier)
            steps.append({"label": "Understood the question", "detail": f"Searched for: *{searched_as}*"})
            step.markdown(steps[-1]["detail"])
            step.update(label=steps[-1]["label"], state="complete", expanded=False)

        step = thinking.status(":shimmer[Searching official sources]", type="step", expanded=True)
        scope, found = compass.search(searched_as)
        hits = [rag.as_dict(h) for h in found]
        steps.append({"label": f"Found {len(hits)} relevant passages", "detail": hits_markdown(hits)})
        step.markdown(steps[-1]["detail"])
        step.update(label=steps[-1]["label"], state="complete", expanded=False)

        seconds = max(1, round(time.monotonic() - started))
        thinking.update(label=thought_for(seconds), state="complete", expanded=False)

        answer = str(st.write_stream(compass.stream_answer(searched_as, [rag.Hit(**h) for h in hits], scope), cursor=CURSOR))
        message: Message = {"role": "assistant", "id": new_id(), "question": prompt, "searched_as": searched_as,
                            "hits": hits, "answer": answer, "steps": steps, "seconds": seconds,
                            "checks": rag.rule_checks(answer)}
        render_details(message)
    return message


# ------------------------------------------------------------------ sidebar
with st.sidebar:
    st.button("New chat", icon=":material/add:", type="primary", width="stretch", on_click=new_chat)
    recent = [(rid, chat) for rid, chat in reversed(chats().items()) if chat]
    if recent:
        st.space("small")
        with st.container(gap="xsmall"):
            st.caption("**RECENT**")
            with st.container(gap=None):
                for rid, chat in recent:
                    label = chat_title(chat)
                    st.button(f"**{label}**" if rid == chat_id() else label, type="tertiary", wrap=False,
                              icon=":material/chat_bubble:", key=f"chat_{rid}", on_click=open_chat, args=(rid,))
    st.space("medium")
    docs = compass.documents()
    with st.expander(f"Documents searched · {len(docs)}", icon=":material/folder_open:"):
        for d in docs:
            st.caption(f"**{d.get('title') or d['file']}**  \n{d.get('agency', '')}"
                       + ("  \n:red-badge[Not in effect]" if d.get("notice") else ""))
        st.caption("Add or remove documents (PDF, .md or .txt) in the app's documents folder, then refresh this page.")
    if waiting := rag.icloud_placeholders(FOLDER):
        st.warning(f"{len(waiting)} document(s) are stored in iCloud, not on this Mac, so they aren't searched: "
                   + ", ".join(waiting) + ". Move the folder out of Desktop/Documents, or right-click it "
                   "in Finder → Keep Downloaded, then refresh.", icon=":material/cloud_download:")
    st.caption(":material/privacy_tip: Ask in general terms. Don't share your SEVIS ID, passport number, "
               "or other personal details.")

# ------------------------------------------------------------------ main
submission = st.chat_input("Ask a question about CPT, OPT, STEM OPT or on-campus work…", submit_mode="stop")
history = messages()
latest = history[-1] if history else None
retrying = bool(st.session_state.pop("retry", False)) and latest is not None and latest["role"] == "user"
prompt = submission or (latest["content"] if retrying and latest else None)

if prompt is None and (picked := st.session_state.pop("pending_prompt", None)):
    prompt = picked

if not history and prompt is None:
    with st.container(horizontal_alignment="center", gap="small"):
        if ICON.exists():
            st.image(str(ICON), width=52)
        st.badge("Official USCIS and ICE sources", icon=":material/verified:", color="blue")
        st.title("Your guide to F-1 work rules", anchor=False, text_alignment="center")
        st.markdown(":gray[Ask about CPT, OPT, STEM OPT and on-campus work. Every answer is written from official "
                    "government pages and links back to them.]", text_alignment="center")
    st.space("small")
    for start in range(0, len(SUGGESTIONS), 3):
        for col, (i, (icon, title, question)) in zip(st.columns(3), enumerate(SUGGESTIONS[start:start + 3], start)):
            with col, st.container(border=True, height="stretch", gap="xsmall"):
                st.button(f"**{title}**", icon=icon, type="tertiary", key=f"suggest_{i}", on_click=ask, args=(question,))
                st.caption(question)
    st.caption(":material/link: Cites official sources &nbsp;·&nbsp; :material/gavel: Flags rules that aren't in "
               "effect &nbsp;·&nbsp; :material/lock: No personal details needed", text_alignment="center")
elif history:
    with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
        st.subheader(chat_title(history, 46), anchor=False, width="content")
        st.download_button("", transcript(history), file_name="f1_compass_chat.md", mime="text/markdown",
                           icon=":material/download:", type="tertiary", on_click="ignore",
                           help="Download the conversation")
    for message in history:
        if message["role"] == "user":
            with st.chat_message("user", avatar=USER_AVATAR):
                st.markdown(message["content"])
        else:
            render_assistant(message)
    if history[-1]["role"] == "user" and prompt is None:
        with st.chat_message("assistant", avatar=BOT_AVATAR):
            with st.container(horizontal=True, vertical_alignment="center"):
                st.caption("This response was interrupted.")
                st.button("Try again", icon=":material/refresh:", type="tertiary", on_click=retry)

if prompt is not None:
    chats()[chat_id()] = chats().pop(chat_id())   # most recent chat first in the sidebar
    if not retrying:
        history.append({"role": "user", "id": new_id(), "content": prompt})
        with st.chat_message("user", avatar=USER_AVATAR):
            st.markdown(prompt)
    earlier = [m for m in history[:-1] if m["role"] == "user" or "answer" in m]
    try:
        history.append(respond(prompt, earlier))
    except Exception as err:  # noqa: BLE001 - OpenAI or network errors: say so; "Try again" appears next run
        st.error(f"Something went wrong while answering: {err}", icon=":material/error:")
        with st.expander("Details for whoever is helping you"):
            st.exception(err)
    else:
        st.rerun()
