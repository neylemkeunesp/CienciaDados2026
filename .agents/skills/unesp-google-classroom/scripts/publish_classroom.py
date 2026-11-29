#!/usr/bin/env python3
"""
Publica Tópico, Material de Aula e Atividade Avaliativa no Google Classroom via API oficial.

Requisitos opcionais (para execução fora do navegador):
    pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib

Requer credenciais OAuth 2.0 (credentials.json ou token.json) associadas à conta docente @unesp.br.
"""
import argparse
import json
import pathlib
import sys

SCOPES = [
    "https://www.googleapis.com/auth/classroom.courses.readonly",
    "https://www.googleapis.com/auth/classroom.topics",
    "https://www.googleapis.com/auth/classroom.courseworkmaterials",
    "https://www.googleapis.com/auth/classroom.coursework.students",
]


def get_service(credentials_path: str, token_path: str):
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ImportError as exc:
        raise RuntimeError(
            "Bibliotecas da Google API não instaladas. Execute:\n"
            "  pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib"
        ) from exc

    creds = None
    token_file = pathlib.Path(token_path)
    if token_file.exists():
        creds = Credentials.from_authorized_user_file(str(token_file), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            cred_file = pathlib.Path(credentials_path)
            if not cred_file.exists():
                raise FileNotFoundError(
                    f"Arquivo OAuth não encontrado: {cred_file}. "
                    "Baixe o OAuth Client ID (Desktop App) no Google Cloud Console "
                    "com a API Google Classroom ativada."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(cred_file), SCOPES)
            creds = flow.run_local_server(port=0)
        token_file.write_text(creds.to_json(), encoding="utf-8")

    return build("classroom", "v1", credentials=creds)


def find_or_create_topic(service, course_id: str, topic_name: str) -> str:
    resp = service.courses().topics().list(courseId=course_id).execute()
    for t in resp.get("topic", []):
        if t.get("name", "").strip().lower() == topic_name.strip().lower():
            return t["topicId"]
    created = service.courses().topics().create(
        courseId=course_id,
        body={"name": topic_name},
    ).execute()
    return created["topicId"]


def build_materials(links: list[dict]) -> list[dict]:
    return [{"link": {"url": item["url"], "title": item["title"]}} for item in links]


def main() -> int:
    parser = argparse.ArgumentParser(description="Publica sessão, material e atividade no Google Classroom da UNESP.")
    parser.add_argument("--payload", help="Caminho para o JSON gerado por prepare_payload.py")
    parser.add_argument("--course-id", help="ID numérico da turma no Google Classroom")
    parser.add_argument("--list-courses", action="store_true", help="Lista as turmas ativas do docente")
    parser.add_argument("--credentials", default="credentials.json", help="Arquivo credentials.json do Google OAuth")
    parser.add_argument("--token", default="token.json", help="Arquivo token.json de cache de autenticação")
    parser.add_argument("--dry-run", action="store_true", help="Apenas mostra as requisições sem publicar")
    parser.add_argument("--state", choices=["PUBLISHED", "DRAFT"], default="PUBLISHED", help="Estado inicial no Classroom")
    args = parser.parse_args()

    if args.dry_run:
        if not args.payload:
            print("Erro: --payload é obrigatório com --dry-run.", file=sys.stderr)
            return 1
        data = json.loads(pathlib.Path(args.payload).read_text(encoding="utf-8"))
        print("=== DRY-RUN: Google Classroom UNESP ===")
        print(f"Turma:     {args.course_id or '<COURSE_ID>'}")
        print(f"Tópico:    {data['topic_name']}")
        print(f"Material:  {data['material']['title']} ({len(data['material']['links'])} anexos)")
        print(f"Atividade: {data['assignment']['title']} ({data['assignment']['max_points']} pts)")
        print(f"Entrega:   {data['due_date']['br']} às {data['due_date']['time_str']} ({args.state})")
        return 0

    service = get_service(args.credentials, args.token)

    if args.list_courses:
        courses = service.courses().list(teacherId="me", courseStates=["ACTIVE"]).execute().get("courses", [])
        for c in courses:
            print(f"{c['id']} | {c['name']} ({c.get('section', 'sem seção')})")
        return 0

    if not args.payload or not args.course_id:
        print("Erro: informe --payload e --course-id (ou use --list-courses).", file=sys.stderr)
        return 1

    data = json.loads(pathlib.Path(args.payload).read_text(encoding="utf-8"))
    topic_id = find_or_create_topic(service, args.course_id, data["topic_name"])
    print(f"✔ Tópico pronto: {data['topic_name']} (ID: {topic_id})")

    # 1. Publica Material de Aula
    mat_body = {
        "title": data["material"]["title"],
        "description": data["material"]["description"],
        "topicId": topic_id,
        "state": args.state,
        "materials": build_materials(data["material"]["links"]),
    }
    mat = service.courses().courseWorkMaterials().create(courseId=args.course_id, body=mat_body).execute()
    print(f"✔ Material publicado: {mat.get('alternateLink', mat['id'])}")

    # 2. Publica Atividade Avaliativa com prazo
    due = data["due_date"]
    cw_body = {
        "title": data["assignment"]["title"],
        "description": data["assignment"]["description"],
        "topicId": topic_id,
        "workType": "ASSIGNMENT",
        "maxPoints": data["assignment"]["max_points"],
        "state": args.state,
        "dueDate": {"year": due["year"], "month": due["month"], "day": due["day"]},
        "dueTime": {"hours": due["hours"], "minutes": due["minutes"]},
        "materials": build_materials(data["assignment"]["links"]),
    }
    cw = service.courses().courseWork().create(courseId=args.course_id, body=cw_body).execute()
    print(f"✔ Atividade publicada: {cw.get('alternateLink', cw['id'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
