#!/usr/bin/env python3
"""Analisa um trecho de vídeo do YouTube com o Gemini, focando em movimento contínuo
(curvas de aceleração, tempos, escalonamento) e não em quadros isolados.

Uso:
  GEMINI_API_KEY=... python3 tools/gemini_video_analysis.py URL --start 60 --end 90 --fps 24 \
      [--model gemini-2.5-pro] [--focus token-link|haste|progressao|geral] [--out saida.md]

Se a chave estiver salva como segredo de rede do ambiente (host generativelanguage.googleapis.com),
GEMINI_API_KEY pode ser qualquer valor: o proxy substitui o cabeçalho.
"""
import argparse, json, os, sys, urllib.request

PROMPTS = {
    "geral": "Descreva o game feel deste trecho: como cada elemento se MOVE ao longo do tempo.",
    "token-link": (
        "Foque no momento em que um token coleta todos os outros tokens do campo. "
        "Descreva: quanto tempo leva a sequência inteira; se os tokens viajam todos juntos ou "
        "escalonados (estime o intervalo entre eles em ms); a trajetória (reta, arco, espiral); a curva "
        "de velocidade (acelera, desacelera, overshoot); mudanças de escala/transparência; partículas; "
        "números que aparecem; se o som muda de tom ao longo da sequência."
    ),
    "haste": (
        "Foque na velocidade do personagem com buffs de velocidade. Descreva: se a aceleração é "
        "instantânea ou suave (estime em ms); se o campo de visão da câmera muda; rastros/partículas; "
        "como a UI mostra as pilhas do buff; o que acontece quando o buff expira."
    ),
    "progressao": (
        "Descreva a progressão mostrada: número de abelhas, equipamentos, campos visitados, "
        "decisões do jogador e em que momento novas habilidades começam a combinar entre si."
    ),
}

BASE = (
    "Você está analisando gameplay como designer de jogos. Analise o MOVIMENTO CONTÍNUO, não "
    "quadros isolados. Para cada efeito visual, dê: gatilho, duração estimada, curva de easing "
    "provável (linear, ease-in, ease-out, ease-out-back, elástico), amplitude e timestamps (mm:ss). "
    "Separe claramente o que você observa do que está inferindo. Responda em português.\n\n"
)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--end", type=int, default=60)
    ap.add_argument("--fps", type=float, default=24)
    ap.add_argument("--model", default=os.environ.get("GEMINI_MODEL", "gemini-2.5-pro"))
    ap.add_argument("--focus", choices=PROMPTS, default="geral")
    ap.add_argument("--out")
    a = ap.parse_args()

    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("Defina GEMINI_API_KEY (ou salve a chave como segredo de rede e use um valor qualquer).")

    body = {
        "contents": [{
            "parts": [
                {
                    "file_data": {"file_uri": a.url},
                    "video_metadata": {
                        "start_offset": f"{a.start}s",
                        "end_offset": f"{a.end}s",
                        "fps": a.fps,
                    },
                },
                {"text": BASE + PROMPTS[a.focus]},
            ]
        }]
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{a.model}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
    )
    with urllib.request.urlopen(req, timeout=600) as r:
        data = json.load(r)
    text = "".join(p.get("text", "") for c in data.get("candidates", [])
                   for p in c.get("content", {}).get("parts", []))
    if a.out:
        with open(a.out, "w") as f:
            f.write(f"# {a.focus} — {a.url} [{a.start}s–{a.end}s @ {a.fps} fps]\n\n{text}\n")
    print(text or json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
