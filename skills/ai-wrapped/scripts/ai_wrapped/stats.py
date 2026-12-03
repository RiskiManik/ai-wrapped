"""Yearly statistics from parsed conversations. Output is numbers and labels only;
message text never leaves this module."""
import re
from collections import Counter
from datetime import datetime, timedelta, timezone

SCHEMA = "ai-wrapped/stats@1"
SESSION_GAP = timedelta(minutes=30)
NIGHT_HOURS = {22, 23, 0, 1, 2, 3, 4}

STOPWORDS = set("""
yang dan di ke dari ini itu untuk dengan pada adalah atau juga tidak bisa akan ada saya aku kamu anda
dia kita kami mereka nya kan lah kah pun sih dong deh nih tuh yah iya gak nggak enggak tak bukan belum sudah
udah lagi masih jadi agar supaya karena kalau jika bila maka tapi tetapi namun serta oleh tentang seperti
sangat lebih paling banyak semua setiap tiap apa siapa mana kapan mengapa kenapa bagaimana gimana berapa
mau ingin perlu harus boleh dapat buat bikin coba tolong bantu minta kasih terima makasih halo hai oke
okay baik bagus dalam luar atas bawah antara sama saja hanya cuma baru lama satu dua tiga para sebuah
seorang hal cara apakah bagi sambil lalu kemudian setelah sebelum saat ketika sedang telah pernah
the and for with that this from your you are was were have has had not but what when where which who
how why can could would should will shall about into over than then them they their there these those
its it's i'm don't does did doing been being also just like more most some such only very much many
any all each other our out get got make made use using need want help please thanks thank hello
chat new untitled conversation percakapan obrolan
membuat buatkan menggunakan mengatasi memperbaiki menambahkan menjelaskan penjelasan cara bantuan
create build fix using add explain write update setup set issue error help request question
import def return self const let var function class null none true false print elif async await
""".split())

_URL = re.compile(r"https?://\S+|www\.\S+|\S+@\S+")
# Pasted code (fenced blocks, even unclosed, and inline `code`) is not "typed words".
_CODE = re.compile(r"```.*?(?:```|$)|`[^`\n]*`", re.DOTALL)
_WORD = re.compile(r"[^\W\d_]+", re.UNICODE)


def _tokens(text, exclude=frozenset()):
    for w in _WORD.findall(_URL.sub(" ", text or "").lower()):
        if len(w) >= 3 and w not in STOPWORDS and w not in exclude:
            yield w


def _fmt_tz(tz):
    off = datetime.now(tz).utcoffset() or timedelta(0)
    sign = "-" if off < timedelta(0) else "+"
    minutes = abs(int(off.total_seconds())) // 60
    return "%s%02d:%02d" % (sign, minutes // 60, minutes % 60)


def _argmax(values):
    return values.index(max(values)) if any(values) else None


def _in_year(convs, year, tz):
    """Yield (conv, [(msg, local_dt), ...]) for conversations with messages in `year` (local time)."""
    for c in convs:
        msgs = []
        for m in c["messages"]:
            ts = m["ts"] or c.get("created_at")
            if ts is None:
                continue
            local = ts.astimezone(tz)
            if local.year == year:
                msgs.append((m, local))
        if msgs:
            yield c, msgs


def _minutes(local_times):
    """sessions-v1: gaps <= 30 min are active time; each session counts at least 1 minute."""
    times = sorted(local_times)
    total, start, prev = 0.0, times[0], times[0]
    for t in times[1:] + [None]:
        if t is None or t - prev > SESSION_GAP:
            total += max(60.0, (prev - start).total_seconds())
            start = t
        prev = t if t is not None else prev
    return total


def _streak(dates):
    best, run, best_end = 0, 0, None
    prev = None
    for d in sorted(dates):
        run = run + 1 if prev and d - prev == timedelta(days=1) else 1
        if run > best:
            best, best_end = run, d
        prev = d
    if not best:
        return {"days": 0, "start": None, "end": None}
    return {"days": best, "start": (best_end - timedelta(days=best - 1)).isoformat(), "end": best_end.isoformat()}


def _moment(c, local, anon):
    return {"id": c["id"], "title": None if anon else c["title"],
            "date": local.date().isoformat(), "time": local.strftime("%H:%M")}


def _persona(user_times, user_words, msgs_per_conv):
    n = len(user_times)
    if not n:
        return "explorer"
    if sum(t.hour in NIGHT_HOURS for t in user_times) / n >= 0.3:
        return "night-owl"
    if sum(t.weekday() >= 5 for t in user_times) / n >= 0.4:
        return "weekend-warrior"
    if user_words / n >= 60:
        return "storyteller"
    if msgs_per_conv >= 20:
        return "deep-diver"
    return "explorer"


def compute_stats(convs, year, tz, name=None, anon=False, exclude_words=(), lang="id"):
    exclude = frozenset(w.lower() for w in exclude_words)
    totals = Counter()
    minutes = 0.0
    user_times, user_dates = [], set()
    words, topics, projects, sources = Counter(), Counter(), Counter(), Counter()
    first = longest = late = None

    for c, msgs in _in_year(convs, year, tz):
        totals["conversations"] += 1
        sources[c["source"]] += 1
        if c.get("project"):
            projects[c["project"]] += 1
        topics.update(set(_tokens(c["title"], exclude)))
        minutes += _minutes([t for _, t in msgs])
        conv_words = 0
        for m, local in msgs:
            n = len((m["text"] or "").split())
            conv_words += n
            if m["role"] == "user":
                totals["messages_user"] += 1
                totals["words_user"] += n
                user_times.append(local)
                user_dates.add(local.date())
                words.update(_tokens(_CODE.sub(" ", m["text"] or ""), exclude))
                if first is None or local < first[1]:
                    first = (c, local)
                if local.hour < 5 and (late is None or local.time() > late[1].time()):
                    late = (c, local)
            else:
                totals["messages_ai"] += 1
                totals["words_ai"] += n
        if longest is None or (len(msgs), conv_words) > (longest[1], longest[2]):
            longest = (c, len(msgs), conv_words, msgs[0][1])

    by_hour, by_weekday, by_month = [0] * 24, [0] * 7, [0] * 12
    for t in user_times:
        by_hour[t.hour] += 1
        by_weekday[t.weekday()] += 1
        by_month[t.month - 1] += 1

    n_conv = totals["conversations"]
    return {
        "schema": SCHEMA,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "year": year,
        "tz": _fmt_tz(tz),
        "lang": lang,
        "sources": [{"name": k, "conversations": v} for k, v in sources.most_common()],
        "user": {"display_name": None if anon else name, "anonymous": bool(anon)},
        "totals": {
            "conversations": n_conv,
            "messages_user": totals["messages_user"],
            "messages_ai": totals["messages_ai"],
            "words_user": totals["words_user"],
            "words_ai": totals["words_ai"],
            "active_days": len(user_dates),
            "minutes_est": int(round(minutes / 60)),
            "minutes_method": "sessions-v1",
        },
        "first_chat": _moment(*first, anon) if first else None,
        "longest": {"id": longest[0]["id"], "title": None if anon else longest[0]["title"],
                    "messages": longest[1], "words": longest[2],
                    "date": longest[3].date().isoformat()} if longest else None,
        "late_night": _moment(*late, anon) if late else None,
        "rhythm": {
            "fav_hour": _argmax(by_hour),
            "busiest_weekday": _argmax(by_weekday),
            "busiest_month": _argmax(by_month),
            "longest_streak": _streak(user_dates),
            "by_hour": by_hour, "by_weekday": by_weekday, "by_month": by_month,
        },
        "topics": [{"label": w, "count": k, "share": round(k / n_conv, 3)}
                   for w, k in sorted(topics.items(), key=lambda x: (-x[1], x[0]))[:5]],
        "projects": [{"label": p, "count": k} for p, k in projects.most_common(5)],
        "top_words": [{"word": w, "count": k} for w, k in sorted(words.items(), key=lambda x: (-x[1], x[0]))[:10]],
        "persona": {"id": _persona(user_times, totals["words_user"],
                                   (totals["messages_user"] + totals["messages_ai"]) / n_conv if n_conv else 0),
                    "source": "rules"},
    }


def build_titles(convs, year, tz):
    """Input for the AI layer: titles and counts only, never message text."""
    rows = [{"id": c["id"], "title": c["title"], "date": msgs[0][1].date().isoformat(),
             "messages": len(msgs), "source": c["source"], "project": c.get("project")}
            for c, msgs in _in_year(convs, year, tz)]
    rows.sort(key=lambda r: r["date"])
    return {"schema": "ai-wrapped/titles@1", "year": year, "conversations": rows}
