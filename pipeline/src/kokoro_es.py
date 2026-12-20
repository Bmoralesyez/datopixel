#!/usr/bin/env python3
"""Voz del canal: Kokoro v1.0 (ONNX) con voz masculina em_santa, español latino (seseo).
Reemplaza a la versión perdida (que usaba espeak-ng). Aquí el texto se convierte a fonemas con un
conversor propio (g2p_es) porque espeak-ng/PyPI no estaban disponibles.

Modelo (descargar de GitHub, NO se guarda en el repo por tamaño):
  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx   (325 MB, sha256 7d5df8ec...)
  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin   (28 MB,  sha256 bca610b8...)
Colocar en ~/kokoro/ (o variable KOKORO_DIR). Requiere numpy y onnxruntime.

Uso:  python3 kokoro_es.py "texto en español" salida.wav [velocidad]
API:  synth(texto, velocidad=1.0) -> (np.float32[24000 Hz])
"""
import os, re, sys, wave
import numpy as np

VOCAB = {k: v for k, v in zip(
    ";:,.!?—…\"()“” ", [1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 15, 16])}
_more = {"A": 24, "I": 25, "O": 28, "Q": 31, "S": 35, "T": 36, "W": 39, "Y": 41, "ᵊ": 42, "a": 43, "b": 44, "c": 45, "d": 46,
         "e": 47, "f": 48, "h": 50, "i": 51, "j": 52, "k": 53, "l": 54, "m": 55, "n": 56, "o": 57, "p": 58, "q": 59, "r": 60,
         "s": 61, "t": 62, "u": 63, "v": 64, "w": 65, "x": 66, "y": 67, "z": 68, "ɑ": 69, "ɐ": 70, "ɒ": 71, "æ": 72, "β": 75,
         "ɔ": 76, "ɕ": 77, "ç": 78, "ɖ": 80, "ð": 81, "ʤ": 82, "ə": 83, "ɚ": 85, "ɛ": 86, "ɜ": 87, "ɟ": 90, "ɡ": 92, "ɥ": 99,
         "ɨ": 101, "ɪ": 102, "ʝ": 103, "ɯ": 110, "ɰ": 111, "ŋ": 112, "ɳ": 113, "ɲ": 114, "ɴ": 115, "ø": 116, "ɸ": 118,
         "θ": 119, "œ": 120, "ɹ": 123, "ɾ": 125, "ɻ": 126, "ʁ": 128, "ɽ": 129, "ʂ": 130, "ʃ": 131, "ʈ": 132, "ʧ": 133,
         "ʊ": 135, "ʋ": 136, "ʌ": 138, "ɣ": 139, "ɤ": 140, "χ": 142, "ʎ": 143, "ʒ": 147, "ʔ": 148, "ˈ": 156, "ˌ": 157,
         "ː": 158, "ʰ": 162, "ʲ": 164, "↓": 169, "→": 171, "↗": 172, "↘": 173, "ᵻ": 177}
VOCAB.update(_more)

V = "aeiouáéíóúü"
WEAK = set("el la los las un una unos unas de del al en y o u a e que se su sus mi mis tu tus por con sin para como si no le les lo me te nos es son fue ya muy más mas ni ha he has han hay al del tras".split())


def _syllables(w):
    """Divide una palabra (minúsculas, con tildes) en sílabas; devuelve lista de cadenas."""
    chars = list(w); n = len(chars)
    def isv(i):
        if chars[i] == 'u' and i > 0 and chars[i - 1] in 'qg' and i + 1 < n and chars[i + 1] in 'eiéí': return False
        return chars[i] in V
    def strong(c): return c in "aeoáéíóú" and c not in "íú" or c in "áéó"
    # núcleos: grupos de vocales (hiato si dos fuertes o tilde en débil)
    nuclei = []; i = 0
    while i < n:
        if isv(i):
            j = i + 1
            while j < n and isv(j):
                a, b = chars[j - 1], chars[j]
                if (a in "aeoáéó" and b in "aeoáéó") or a in "íú" or b in "íú":
                    break
                j += 1
            nuclei.append((i, j)); i = j
        else: i += 1
    if not nuclei: return [w]
    cuts = [0]
    for k in range(1, len(nuclei)):
        s_prev, e_prev = nuclei[k - 1]; s, e = nuclei[k]
        cons = w[e_prev:s]
        if len(cons) == 0: cut = e_prev
        elif len(cons) == 1: cut = e_prev
        elif cons[-2:] in ('qu', 'gu') and (len(cons) == 2 or True): cut = s - 2
        else:
            if cons[-2:] in ("pl", "pr", "bl", "br", "fl", "fr", "tr", "dr", "cl", "cr", "gl", "gr", "kl", "kr", "ch", "ll", "rr") and len(cons) >= 2:
                cut = s - 2
            else:
                cut = s - 1
        cuts.append(cut)
    cuts.append(n)
    return [w[cuts[k]:cuts[k + 1]] for k in range(len(cuts) - 1)]


def _stress_index(w, syl):
    for k, s in enumerate(syl):
        if any(c in "áéíóú" for c in s): return k
    if len(syl) == 1: return 0
    last = w[-1]
    if last in "aeiouns": return len(syl) - 2
    return len(syl) - 1


def _phon_syl(s, prev_char, next_syl_first):
    """Convierte una sílaba (ya normalizada) a fonemas (sin marca de acento)."""
    out = []; i = 0; n = len(s); silent = -1
    def nxt(k=1): return s[i + k] if i + k < n else (next_syl_first if i + k == n else "")
    while i < n:
        c = s[i]; two = s[i:i + 2]
        if two == "ch": out.append("ʧ"); i += 2; continue
        if two == "ll": out.append("ʝ"); i += 2; continue
        if two == "rr": out.append("r"); i += 2; continue
        if two == "qu" and nxt(2) in "eiéí": out.append("k"); silent = i + 1; i += 2; continue
        if two == "gu" and nxt(2) in "eiéí": out.append("ɡ"); silent = i + 1; i += 2; continue
        if c == "c": out.append("s" if nxt() in "eiéí" else "k")
        elif c == "g": out.append("x" if nxt() in "eiéí" else "ɡ")
        elif c == "q": out.append("k")
        elif c == "z": out.append("s")
        elif c == "j": out.append("x")
        elif c == "h": pass
        elif c == "ñ": out.append("ɲ")
        elif c == "v": out.append("b")
        elif c == "w": out.append("w")
        elif c == "y":
            out.append(("j" if (i > 0 and s[i - 1] in "aeoáéó") else "i") if (i == n - 1 and not next_syl_first) else "ʝ")
        elif c == "x": out.append("k"); out.append("s")
        elif c == "r":
            out.append("r" if (i == 0 and prev_char == "") or prev_char in "nls" and i == 0 else "ɾ")
        elif c in "áéíóúü":
            out.append({"á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u"}[c])
        elif c in "aeiou":
            # semivocales dentro de diptongo
            prev = s[i - 1] if i > 0 and i - 1 != silent else ""
            nx = s[i + 1] if i + 1 < n else ""
            if c == "i":
                out.append("j" if (nx and nx in "aeouáéóú") or (prev and prev in "aeoáéó" and not (nx and nx in V)) else "i")
            elif c == "u":
                out.append("w" if (nx and nx in "aeioáéíóy" and i != silent) or (prev and prev in "aeoáéó") else "u")
            else: out.append(c)
        elif c in "bcdfklmnpstw": out.append(c)
        else: out.append(c)
        i += 1
    return out


NOMBRES = {
 "maradona": "maɾaðˈona", "shilton": "ʃˈiltoŋ", "fenwick": "fˈenwik", "azteca": "asˈteka", "inglaterra": "iŋɡlatˈeřa" if False else "iŋɡlatˈeɾa",
 "antikythera": "antikˈiteɾa", "antiquitera": "antikˈiteɾa", "atenas": "atˈenas", "esponjas": "espˈoŋxas",
 "chamberlain": "ʧˈambeɾlin", "wilt": "wˈilt", "hershey": "xˈeɾʃi", "knicks": "nˈiks", "warriors": "wˈarjoɾs", "nba": "ˈene βe ˈa", "ap": "ˈa ˈpe",
 "costar": "kˈostaɾ", "hubble": "ˈuβel", "nasa": "nˈasa",
 "phelps": "fˈelps", "cavic": "ʧˈavik", "haise": "xˈejs", "swigert": "swˈigeɾt", "lovell": "lˈoβel", "fred": "fɾˈed", "jack": "ʝˈak",
 "bannister": "bˈanisteɾ", "brasher": "bɾˈaʃeɾ", "chataway": "ʧˈatawei", "landy": "lˈandi", "john": "ʝˈon", "chris": "kɾˈis", "oxford": "ˈoksfoɾd",
 "tim": "tˈim", "gay": "ɡˈei", "willie": "wˈili", "moss": "mˈos", "richard": "ɾˈiʧaɾd", "price": "pɾˈajs", "nebraska": "neβɾˈaska", "american": "amˈeɾikan", "journal": "ʝˈoɾnal", "physics": "fˈisiks", "nfl": "ˈene ˈefe ˈele",
 "tsukuba": "tsukˈuβa", "asai": "asˈai", "bear": "bˈeɾ", "joy": "ʝˈoi", "thomas": "tˈomas", "mit": "ˈeme ˈi tˈe", "gelfand": "ɡˈelfand", "ollie": "ˈoli", "education": "edukˈeiʃon", "dias": "dˈias", "carvalho": "kaɾβˈaʎo", "vianna": "βiˈana", "plunkett": "plˈankit", "dupont": "dupˈont", "rebok": "ɾˈeβok", "oak": "ˈok", "ridge": "ɾˈiʤ", "teflon": "teflˈon", "berkoff": "bˈeɾkof", "harvard": "ˈaɾβaɾd", "fina": "fˈina", "daichi": "dˈaiʧi", "suzuki": "susˈuki", "pfas": "pˈefas", "rittmann": "ɾˈitman", "pnas": "pˈenas", "arizona": "aɾisˈona", "palladium": "palˈadjum", "paladio": "palˈadjo", "maughmer": "mˈɔmeɾ", "penn": "pˈen", "state": "estˈeit", "boomerang": "bumeɾˈan", "bumerang": "bumeɾˈan", "kasparov": "kaspˈaɾof", "deep": "dˈip", "blue": "blˈu", "murray": "mˈuɾei", "campbell": "kˈambel", "ibm": "ˈi bˈe ˈeme", "uwe": "ˈuβe", "hohn": "ˈon", "zelezny": "ʒˈelezni", "jena": "ʝˈena", "enigma": "eniɡmˈa", "turing": "tˈuɾin", "bombe": "bˈomba", "welchman": "wˈeltʃman", "rejewski": "ɾeˈefski", "bletchley": "blˈetʃli", "garrett": "gˈaɾet", "mcnamara": "maknamˈaɾa", "nazaré": "nazaɾˈe", "clarence": "klˈaɾens", "hickman": "ˈikman", "chara": "tʃˈaɾa", "slapshot": "eslˈapʃot", "riazantsev": "rjazˈantsef", "mclaren": "maklˈaɾen", "catar": "katˈaɾ", "indycar": "indikˈaɾ", "nascar": "naskˈaɾ", "tapetum": "tapˈetum", "bentley": "bˈentli", "wilson": "wˈilson", "estroncio": "estɾˈonsjo", "mercedonio": "meɾsedˈonjo", "biles": "bˈailes", "simone": "simˈone", "qantas": "kwˈantas", "newtons": "nˈeu̯tons", "newton": "nˈeu̯ton", "brinicle": "bɾˈinikol", "bbc": "bˈe bˈe sˈe",
 "owens": "ˈowens", "jesse": "ʝˈesi", "ann": "ˈan", "arbor": "ˈaɾboɾ", "big": "bˈig",
 "marey": "maɾˈei", "etienne": "etjˈen", "jules": "ʝˈul", "kane": "kˈan", "scher": "eskˈeɾ",
 "isner": "ˈisneɾ", "mahut": "maˈut", "wimbledon": "wˈimbeldon", "nicolas": "nikolˈas", "aces": "ˈejses",
 "abebe": "aβˈeβe", "bikila": "bikˈila", "rhadi": "ɾˈadi", "abdesselem": "aβðeselˈem", "axum": "ˈaksum", "constantino": "konstantˈino", "ben": "bˈen",
 "tiento": "tjˈento", "langenus": "laŋɡˈenus", "mánchester": "mˈanʧesteɾ", "centenario": "senteɴˈaɾjo",
 "comăneci": "komanˈeʧ", "comaneci": "komanˈeʧ", "nadia": "nˈaðja", "montreal": "montɾeˈal", "omega": "omˈeɣa",
 "kipchoge": "kipʧˈoɡe", "eliud": "eljˈuð", "duplantis": "duplˈantis", "armand": "aɾmˈand", "mondo": "mˈondo",
 "hongchan": "xˈoŋʧan", "quan": "kwˈan", "chen": "ʧˈen", "yuxi": "ʝuʃˈi", "zelezny": "ʒelˈezni", "železný": "ʒelˈezni",
 "jan": "ʝˈan", "uwe": "ˈuβe", "hohn": "xˈon", "lavillenie": "laβilenˈi", "renaud": "renˈo", "uppsala": "upsˈala",
 "marie": "maɾˈi", "curie": "kuɾˈi", "devon": "dˈeβon", "allen": "ˈalen", "usain": "usˈajn", "bolt": "bˈolt",
 "yohan": "ʝoˈan", "blake": "blˈejk", "daegu": "dˈeɡu", "viena": "βjˈena", "ineos": "ˈineos", "gregorio": "ɡɾeɡˈoɾjo",
 "elizabeth": "elisˈaβet", "petranoff": "petɾanˈof", "nordic": "nˈoɾðik", "hohn,": "xˈon", "arxiv": "ˈaɾkaiβ",
 "marmo": "mˈaɾmo", "finlandeses": "finlandˈeses", "ísis": "ˈisis",
}
def word_ipa(w):
    w = w.lower()
    if w in NOMBRES: return NOMBRES[w]
    w = w.replace("ü", "ü")
    syl = _syllables(w)
    si = _stress_index(w, syl)
    stressed = w not in WEAK
    res = []; prev = ""
    for k, s in enumerate(syl):
        ph = _phon_syl(s, prev, syl[k + 1][0] if k + 1 < len(syl) else "")
        # alófonos suaves entre vocales: b d g -> β ð ɣ
        for j, p in enumerate(ph):
            before = ph[j - 1] if j > 0 else (res[-1] if res else "")
            if p in ("b", "d", "ɡ") and before and before[-1] in "aeiouwj" and k + 0 >= 0 and not (k == 0 and j == 0):
                ph[j] = {"b": "β", "d": "ð", "ɡ": "ɣ"}[p]
        if k == si and stressed:
            pos = next((q for q, x in enumerate(ph) if x in "aeiou"), 0)
            ph = ph[:pos] + ["ˈ"] + ph[pos:]
        res.extend(ph); prev = s[-1:]
    return "".join(res)


def g2p_es(text):
    t = text.replace("«", "“").replace("»", "”").replace("¿", "").replace("¡", "").replace("-", " ").replace("–", ",").replace("—", ",")
    out = []
    for tok in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+|[;:,.!?…\"“”()]|\d+", t):
        if re.match(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]", tok): out.append(word_ipa(tok))
        else: out.append(tok)
    s = " ".join(out)
    s = re.sub(r" ([;:,.!?…\"”)])", r"\1", s)
    # b d g iniciales de palabra tras vocal/semivocal (sin pausa): oclusiva -> aproximante
    def _sp(m):
        return m.group(1) + " " + {"b": "β", "d": "ð", "ɡ": "ɣ"}[m.group(2)]
    s = re.sub(r"([aeiouwj]) ([bdɡ])", _sp, s)
    s = re.sub(r"([aeiouwj]) (ˈ)([bdɡ])", lambda m: m.group(1) + " " + {"b": "β", "d": "ð", "ɡ": "ɣ"}[m.group(3)] + "ˈ", s) if False else s
    return s


_sess = None; _voices = None
def _load():
    global _sess, _voices
    if _sess is None:
        import onnxruntime as ort
        d = os.environ.get("KOKORO_DIR", os.path.expanduser("~/kokoro"))
        _sess = ort.InferenceSession(os.path.join(d, "kokoro-v1.0.onnx"), providers=["CPUExecutionProvider"])
        _voices = np.load(os.path.join(d, "voices-v1.0.bin"), allow_pickle=True)
    return _sess, _voices


def synth(text, speed=1.0, voice="em_santa", pad=0.0):
    sess, voices = _load()
    chunks = [c for c in re.split(r"(?<=[.!?])\s+", text.strip()) if c]
    wavs = []
    for c in chunks:
        ph = g2p_es(c)
        ids = [VOCAB[ch] for ch in ph if ch in VOCAB][:509]
        style = voices[voice][len(ids)]
        a = sess.run(None, {"tokens": np.array([[0] + ids + [0]], dtype=np.int64), "style": style.astype(np.float32),
                            "speed": np.array([speed], dtype=np.float32)})[0]
        wavs.append(a.astype(np.float32)); wavs.append(np.zeros(int(24000 * 0.26), np.float32))
    return np.concatenate(wavs[:-1]) if wavs else np.zeros(1, np.float32)


def write_wav(path, a, sr=24000):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    a = synth(sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1.0)
    write_wav(sys.argv[2], a); print(len(a) / 24000, "s")
