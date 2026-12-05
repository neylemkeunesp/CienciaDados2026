#!/usr/bin/env bash
#
# Compila todas as lâminas Beamer do curso "Ciência dos Dados I" (Edição 2026).
#
# Motor: xelatex (UTF-8 nativo). O pdflatex falha com
#   "Invalid UTF-8 byte sequence" nos trechos acentuados dentro de lstlisting
#   (ex.: Aula12/slides_aula12.tex, rótulo 'Modelo Teórico').
#
# O tema institucional vive em slides/style/. Os arquivos .tex referenciam-no
# por \usepackage{beamer_theme_cienciadados2026}, então o TEXINPUTS precisa
# apontar para esse diretório — caso contrário o build falha com
#   "File `beamer_theme_cienciadados2026.sty' not found."
#
# Uso:
#   ./scripts/compile_all_slides.sh            # compila tudo
#   ./scripts/compile_all_slides.sh Aula12     # compila apenas a(s) aula(s) indicada(s)

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

STYLE_DIR="$ROOT/slides/style"
ENGINE="${LATEX_ENGINE:-xelatex}"
PASSES="${LATEX_PASSES:-2}"

if ! command -v "$ENGINE" >/dev/null 2>&1; then
    echo "ERRO: motor '$ENGINE' não encontrado no PATH."
    echo "Instale texlive-xetex ou defina LATEX_ENGINE=pdflatex (apenas para decks sem acentos em lstlisting)."
    exit 1
fi

mkdir -p pdf_slides

# Lista de aulas: argumentos do script ou todas as aulas com .tex principal.
if [ "$#" -gt 0 ]; then
    AULAS=("$@")
else
    AULAS=()
    for d in Aula*/; do
        a="${d%/}"
        [ -f "$a/slides_aula$(echo "${a#Aula}" | sed 's/^0*//' | awk '{printf "%02d", $1}').tex" ] && AULAS+=("$a")
    done
fi

# Objetos extras (deck alternativo da mesma aula) — compilados junto quando existem.
EXTRA_OBJETS=(
    "Aula02/slides_aula02_linguagens_paradigmas.tex"
    "Aula09/slides_aula09_pratica.tex"
    "Aula11/slides_aula11_sc26.tex"
    "Aula12/slides_aula12_visualizacao_cientifica.tex"
)

FALHAS=0
GERADOS=0

compilar_deck() {
    local tex_rel="$1"
    local dir base
    dir="$(dirname "$tex_rel")"
    base="$(basename "$tex_rel")"

    [ -f "$tex_rel" ] || return 0

    echo "--------------------------------------------------"
    echo "Compilando: $tex_rel  (motor: $ENGINE, $PASSES passes)"
    echo "--------------------------------------------------"

    local rc=0
    for _ in $(seq 1 "$PASSES"); do
        ( cd "$dir" && TEXINPUTS="$STYLE_DIR:" "$ENGINE" -interaction=nonstopmode -halt-on-error "$base" >/dev/null 2>&1 )
        rc=$?
        [ $rc -ne 0 ] && break
    done

    local pdf="$dir/${base%.tex}.pdf"
    if [ $rc -eq 0 ] && [ -f "$pdf" ]; then
        # Copia para o diretório consolidado de handouts.
        local aula="$(basename "$dir")"
        local destino
        if printf '%s\n' "${EXTRA_OBJECTS[@]}" | grep -qx "$tex_rel"; then
            # Deck alternativo: preserva o nome próprio no diretório de handouts.
            destino="$ROOT/pdf_slides/${aula}_${base%.tex}.pdf"
        else
            # Deck principal da aula: nome canônico <Aula>_Slides.pdf
            destino="$ROOT/pdf_slides/${aula}_Slides.pdf"
        fi
        cp "$pdf" "$destino"
        echo "✔ OK: $pdf"
        echo "  handout: pdf_slides/$(basename "$destino")"
        GERADOS=$((GERADOS + 1))
    else
        echo "❌ FALHA ao compilar $tex_rel (exit=$rc)"
        echo "   Último erro:"
        grep -a -m 3 -E "^!" "$dir/${base%.tex}.log" 2>/dev/null | sed 's/^/     /'
        FALHAS=$((FALHAS + 1))
    fi
}

for aula in "${AULAS[@]}"; do
    num=$(echo "${aula#Aula}" | sed 's/^0*//')
    num_fmt=$(printf "%02d" "$num")
    compilar_deck "$aula/slides_aula${num_fmt}.tex"
done

# Extras só quando o build é completo (evita gerar handout extra ao compilar 1 aula).
if [ "$#" -eq 0 ]; then
    for extra in "${EXTRA_OBJECTS[@]}"; do
        compilar_deck "$extra"
    done
fi

echo ""
echo "=================================================="
echo "Compilados com sucesso: $GERADOS | Falhas: $FALHAS"
echo "Handouts consolidados em: pdf_slides/"
ls -lh pdf_slides/ | tail -n +2
echo "=================================================="

[ "$FALHAS" -eq 0 ] || exit 1
