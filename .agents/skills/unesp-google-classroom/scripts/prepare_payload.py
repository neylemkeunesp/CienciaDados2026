#!/usr/bin/env python3
"""
Prepara o payload estruturado para publicação de uma aula no Google Classroom (UNESP).
Usa apenas a biblioteca padrão do Python (sem dependências externas).
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

GITHUB_REPO = "neylemkeunesp/CienciaDados2026"
GITHUB_BRANCH = "main"


def colab_url(rel_path: str) -> str:
    return f"https://colab.research.google.com/github/{GITHUB_REPO}/blob/{GITHUB_BRANCH}/{rel_path}"


def github_blob_url(rel_path: str) -> str:
    return f"https://github.com/{GITHUB_REPO}/blob/{GITHUB_BRANCH}/{rel_path}"


def extract_classroom_description(tarefa_md: pathlib.Path) -> str:
    if not tarefa_md.exists():
        return ""
    text = tarefa_md.read_text(encoding="utf-8")
    m = re.search(r"```markdown\s*\n(.*?)\n```", text, flags=re.DOTALL)
    if m:
        return m.group(1).strip()
    return text.strip()


def check_unpushed_files(repo_root: pathlib.Path, aula_dir_name: str) -> list[str]:
    try:
        out = subprocess.check_output(
            ["git", "status", "--porcelain", aula_dir_name],
            cwd=repo_root,
            text=True,
            stderr=subprocess.DEVNULL,
        )
        return [line.strip() for line in out.splitlines() if line.strip()]
    except Exception:
        return []


def main() -> int:
    parser = argparse.ArgumentParser(description="Prepara payload de publicação para o Google Classroom (UNESP).")
    parser.add_argument("--aula", required=True, help="Nome da pasta da aula (ex.: Aula12)")
    parser.add_argument("--topic", required=True, help="Nome da sessão/tópico no Classroom (ex.: Visualização Científica)")
    parser.add_argument("--due-days", type=int, default=8, help="Prazo de entrega em dias a partir de hoje (padrão: 8)")
    parser.add_argument("--due-time", default="23:59", help="Horário limite de entrega HH:MM (padrão: 23:59)")
    parser.add_argument("--points", type=int, default=10, help="Pontuação da atividade (padrão: 10)")
    parser.add_argument("--repo-root", default=".", help="Raiz do repositório")
    parser.add_argument("--output", help="Arquivo JSON opcional para salvar o payload")
    args = parser.parse_args()

    repo_root = pathlib.Path(args.repo_root).resolve()
    aula_dir = repo_root / args.aula
    if not aula_dir.is_dir():
        print(f"Erro: diretório da aula não encontrado: {aula_dir}", file=sys.stderr)
        return 1

    today = datetime.date.today()
    due_date = today + datetime.timedelta(days=args.due_days)
    due_hour, due_minute = [int(x) for x in args.due_time.split(":")]

    # Identifica arquivos voltados ao aluno (explicitamente excluindo Gabarito)
    practice_nb = aula_dir / f"{args.aula}_Pratica.ipynb"
    exercise_nbs = sorted(
        p for p in aula_dir.glob("Lista_Exercicios*.ipynb")
        if "gabarito" not in p.name.lower()
    )
    slides_pdfs = sorted(aula_dir.glob("slides_*.pdf"))
    tarefa_md = aula_dir / "classroom_tarefa.md"

    material_links = []
    if practice_nb.exists():
        rel = f"{args.aula}/{practice_nb.name}"
        material_links.append({
            "title": f"Caderno Prático ({args.aula}) - Google Colab",
            "url": colab_url(rel),
            "local_path": str(practice_nb),
        })
    for pdf in slides_pdfs:
        rel = f"{args.aula}/{pdf.name}"
        material_links.append({
            "title": f"Slides da Aula ({pdf.name})",
            "url": github_blob_url(rel),
            "local_path": str(pdf),
        })

    assignment_links = []
    for nb in exercise_nbs:
        rel = f"{args.aula}/{nb.name}"
        assignment_links.append({
            "title": f"Lista de Exercícios ({nb.name}) - Google Colab",
            "url": colab_url(rel),
            "local_path": str(nb),
        })

    description = extract_classroom_description(tarefa_md)
    if not description:
        description = (
            f"Prezados(as) estudantes,\n\n"
            f"Acesse os materiais da seção {args.topic} e entregue a atividade até "
            f"{due_date.strftime('%d/%m/%Y')} às {args.due_time}."
        )

    unpushed = check_unpushed_files(repo_root, args.aula)

    payload = {
        "institution": "UNESP -- Instituto de Biociências de Botucatu (IBB)",
        "aula": args.aula,
        "topic_name": args.topic,
        "created_date": today.isoformat(),
        "due_date": {
            "iso": due_date.isoformat(),
            "br": due_date.strftime("%d/%m/%Y"),
            "year": due_date.year,
            "month": due_date.month,
            "day": due_date.day,
            "hours": due_hour,
            "minutes": due_minute,
            "time_str": args.due_time,
            "days_from_today": args.due_days,
        },
        "material": {
            "title": f"{args.aula} - Material de Aula: {args.topic}",
            "description": (
                f"Prezados(as) estudantes,\n\n"
                f"Seguem os materiais da seção {args.topic}:\n"
                f"- Caderno Prático em Python (Parte I com exemplos progressivos usando Automobile price data.csv + Parte II de visualização científica avançada);\n"
                f"- Lâminas da aula em PDF.\n\n"
                f"Bons estudos!"
            ),
            "links": material_links,
        },
        "assignment": {
            "title": f"{args.aula} - Atividade Avaliativa: {args.topic}",
            "description": description,
            "max_points": args.points,
            "links": assignment_links,
        },
        "git_uncommitted_in_aula": unpushed,
        "excluded_instructor_files": sorted(p.name for p in aula_dir.glob("*Gabarito*")),
    }

    output_json = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.output:
        pathlib.Path(args.output).write_text(output_json + "\n", encoding="utf-8")
        print(f"✔ Payload salvo em: {args.output}")
    else:
        print(output_json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
