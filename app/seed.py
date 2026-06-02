from .models import User, Section, Item
from .auth import hash_password
from python_slugify import slugify


SECTIONS = [
    {"slug": "corpo-clinico",         "name": "Corpo Clínico",             "icon": "👨‍⚕️", "order": 1},
    {"slug": "convenios",             "name": "Convênios",                  "icon": "🤝",  "order": 2},
    {"slug": "valores-consulta",      "name": "Valores Consulta",           "icon": "💰",  "order": 3},
    {"slug": "exames",                "name": "Exames",                     "icon": "🔬",  "order": 4},
    {"slug": "procedimentos-dermato", "name": "Procedimentos Dermato",      "icon": "💉",  "order": 5},
    {"slug": "formas-pagamento",      "name": "Formas de Pagamento",        "icon": "💳",  "order": 6},
    {"slug": "telefones",             "name": "Telefones Úteis",            "icon": "📞",  "order": 7},
    {"slug": "ramais",                "name": "Ramais / E-mails",           "icon": "📧",  "order": 8},
    {"slug": "prazo-retorno",         "name": "Prazo de Retorno",           "icon": "📅",  "order": 9},
    {"slug": "formularios",           "name": "Formulários",                "icon": "📋",  "order": 10},
    {"slug": "parcerias",             "name": "Parcerias",                  "icon": "🌐",  "order": 11},
    {"slug": "ferramentas",           "name": "Ferramentas",                "icon": "🔧",  "order": 12},
]

# (section_slug, title, kind, url, description)
ITEMS = [
    # CORPO CLÍNICO
    ("corpo-clinico", "Médicos – AppSheet", "link",
     "https://www.appsheet.com/start/f244ee12-82aa-4821-8ba8-e0ca97a5",
     "Lista completa do corpo clínico"),

    # CONVÊNIOS
    ("convenios", "33 Doctor",                "link", "https://www.appsheet.com/start/655ac15d-bb29-48ea-9eb9-e8b6520a", ""),
    ("convenios", "Allianz",                  "link", "https://www.appsheet.com/start/ddcac3d7-38a7-4cb7-ba80-8390468f", ""),
    ("convenios", "Amplimed",                 "link", "https://www.appsheet.com/start/6be20eae-3616-4c58-ab91-19d7578e", ""),
    ("convenios", "AMS Vidas",                "link", "https://www.appsheet.com/start/465c2413-27b8-4824-9bce-9b674385", ""),
    ("convenios", "Arlindo Gusmão",           "link", "https://www.appsheet.com/start/db8072a0-6f95-474e-9165-986f025f", ""),
    ("convenios", "Assefaz",                  "link", "https://www.appsheet.com/start/96704813-92e2-4517-8c34-65ac0c18", ""),
    ("convenios", "Ativia",                   "link", "https://www.appsheet.com/start/3b41aa14-a679-4e7e-a636-2e3e176d", ""),
    ("convenios", "AVUS",                     "link", "https://www.appsheet.com/start/ddcac3d7-38a7-4cb7-ba80-8390468f", ""),
    ("convenios", "Be One",                   "link", "https://www.appsheet.com/start/ddeca45f-e04b-4ac0-a89e-987bd5a9", ""),
    ("convenios", "Bradesco",                 "link", "https://www.appsheet.com/start/2c4ca458-a2d5-4b2a-b7be-8a3f9996", ""),
    ("convenios", "Bukmed",                   "link", "https://www.appsheet.com/start/95d9eef9-aabc-45b5-b03e-a139e296", ""),
    ("convenios", "Cooper",                   "link", "https://www.appsheet.com/start/8b0cc39c-1020-45f9-ba8e-fca8b474", ""),
    ("convenios", "Cruz Azul",                "link", "https://www.appsheet.com/start/8f6226ff-069f-4a4d-945f-32be094b", ""),
    ("convenios", "Dona Saúde",               "link", "https://www.appsheet.com/start/057c5b32-a527-4022-a3f8-7914c529", ""),
    ("convenios", "Dr. Achei",                "link", "https://www.appsheet.com/start/54182763-9018-4d06-ae84-d5d83565", ""),
    ("convenios", "Dr. 123",                  "link", "https://www.appsheet.com/start/655ac15d-bb29-48ea-9eb9-e8b6520a", ""),
    ("convenios", "Dr. Exame",                "link", "https://www.appsheet.com/start/50a845d0-60a1-45d7-892e-9ba1dfdf", ""),
    ("convenios", "Economus",                 "link", "https://www.appsheet.com/start/98aa6bcb-af52-4ca3-bd58-53528696", ""),
    ("convenios", "Endovale",                 "link", "https://www.appsheet.com/start/db4cf126-e422-4d72-ac5a-434cd0ab", ""),
    ("convenios", "Ezmedi",                   "link", "https://www.appsheet.com/start/d6099dc9-9d14-47b9-bdd2-26738c88", ""),
    ("convenios", "Florescer",                "link", "https://www.appsheet.com/start/cc7665b9-dc91-4cd6-ba96-2678f534", ""),
    ("convenios", "Funcesp Vivest",           "link", "https://www.appsheet.com/start/a09a6c6d-d3c3-4b0c-8102-511f1663", ""),
    ("convenios", "Gama Saúde",               "link", "https://www.appsheet.com/start/1430fc8a-c1a8-4919-a7b2-60d63196", ""),
    ("convenios", "GEAP",                     "link", "https://www.appsheet.com/start/d879fe17-96d6-4700-83eb-c1cdb7df", ""),
    ("convenios", "Go Care",                  "link", "https://www.appsheet.com/start/e406e9cd-6ab8-4a84-9bd8-07aa70c3", ""),
    ("convenios", "Grupo MedNet",             "link", "https://www.appsheet.com/start/079e41c7-e9dd-40a4-b5d9-5d7213b3", ""),
    ("convenios", "Hapvida",                  "link", "https://www.appsheet.com/start/f722335b-3344-48ea-b2cd-c67a83e0", ""),
    ("convenios", "Hospital Francisca Júlia", "link", "https://www.appsheet.com/start/e406e9cd-6ab8-4a84-9bd8-07aa70c3", ""),
    ("convenios", "Iamspe",                   "link", "https://www.appsheet.com/start/9d8c101f-3c04-4d27-b5ba-248bdd43", ""),
    ("convenios", "Instituto Prime Saúde",    "link", "https://www.appsheet.com/start/12f09e72-63f3-47c5-9229-ff1cb2c5", ""),
    ("convenios", "Interclínicas",            "link", "https://www.appsheet.com/start/ef6739a3-40fe-45bc-a721-e24a56ca", ""),
    ("convenios", "Juntos Benefícios",        "link", "https://www.appsheet.com/start/95e0843c-f2e8-4139-9a96-db5b7253", ""),
    ("convenios", "Leader",                   "link", "https://www.appsheet.com/start/f70f5775-92a5-468d-974c-7d04e9b5", ""),
    ("convenios", "Life",                     "link", "https://www.appsheet.com/start/079e5f87-431d-44d5-befc-cac17f27", ""),
    ("convenios", "MDImagem",                 "link", "https://www.appsheet.com/start/1e044ae1-025c-4d79-b3e8-6b555bcd", ""),
    ("convenios", "Mediservice",              "link", "https://www.appsheet.com/start/96efa0d8-6666-4ad7-a782-e0cf8649", ""),
    ("convenios", "Medprev",                  "link", "https://www.appsheet.com/start/4aefb8e0-cdfa-46ff-90ed-3428379b", ""),
    ("convenios", "Neurovitta",               "link", "https://www.appsheet.com/start/506afd2e-1316-4600-b5e5-b6081599", ""),
    ("convenios", "Notre Dame",               "link", "https://www.appsheet.com/start/027eb40e-7a88-4d98-a479-d73fc75a", ""),
    ("convenios", "Oftalmo Clínica",          "link", "https://www.appsheet.com/start/5ebb5110-6d79-4a34-9daa-2f9b0a13", ""),
    ("convenios", "Phoccus Fisioterapia",     "link", "https://www.appsheet.com/start/f863b8e3-aef3-4e24-a47f-fd9fd638", ""),
    ("convenios", "Policlin",                 "link", "https://www.appsheet.com/start/170ea503-314b-418c-bb7c-e3245a9d", ""),
    ("convenios", "Porto Seguro",             "link", "https://www.appsheet.com/start/83dba046-773a-4e31-b37c-ece8d4e7", ""),
    ("convenios", "Postal Saúde",             "link", "https://www.appsheet.com/start/ee372140-d11a-4776-92d9-2a2e7764", ""),
    ("convenios", "Prestomed",                "link", "https://www.appsheet.com/start/9c74cfd6-b1ec-4b0b-b732-a39d58c6", ""),
    ("convenios", "Proasa",                   "link", "https://www.appsheet.com/start/fa2a9962-9134-4bc9-af04-f3b889ca", ""),
    ("convenios", "Proquality",               "link", "https://www.appsheet.com/start/7bd83f58-5b4d-4f77-94cd-3ec3d682", ""),
    ("convenios", "Rede Mais Saúde",          "link", "https://www.appsheet.com/start/a35ea3ae-79e7-4dc9-96f2-df058236", ""),
    ("convenios", "Santa Casa",               "link", "https://www.appsheet.com/start/c7183951-ae97-4501-bd90-f95ed5b1", ""),
    ("convenios", "Santa Casa – Triaz",       "link", "https://www.appsheet.com/start/d4b286cc-ab02-447c-a76c-0436c98f", ""),
    ("convenios", "São Francisco",            "link", "https://www.appsheet.com/start/5240e1bb-c66e-42d6-9bf0-0acbc12c", ""),
    ("convenios", "Sepaco",                   "link", "https://www.appsheet.com/start/5d78f505-1134-4945-8347-55a6ba1f", ""),
    ("convenios", "Sindesporte",              "link", "https://www.appsheet.com/start/51028220-9492-4655-963a-c478ab51", ""),
    ("convenios", "Sonavi",                   "link", "https://www.appsheet.com/start/91167664-48f6-4d0f-9227-ddf796ea", ""),
    ("convenios", "S.P.A. Saúde",             "link", "https://www.appsheet.com/start/634bf5c8-769f-4e3b-bab4-cdb58577", ""),
    ("convenios", "SulAmérica",               "link", "https://www.appsheet.com/start/230e40cf-e89b-4b2b-bfeb-e9a59a25", ""),
    ("convenios", "Tempo Assist",             "link", "https://www.appsheet.com/start/3b41aa14-a679-4e7e-a636-2e3e176d", ""),
    ("convenios", "Tem + Saúde",              "link", "https://www.appsheet.com/start/57bed250-b964-4270-84ef-2b11c815", ""),
    ("convenios", "Tomovale",                 "link", "https://www.appsheet.com/start/842fd9bd-3501-4e52-bfb4-ccf74d23", ""),
    ("convenios", "Total Medcare",            "link", "https://www.appsheet.com/start/66a64f48-5fe0-4696-8c3b-23a4bfc9", ""),
    ("convenios", "Única Saúde",              "link", "https://www.appsheet.com/start/0b82ebd1-f8bb-40b2-8eeb-007d68b5", ""),
    ("convenios", "Unimed SJC",               "link", "https://www.appsheet.com/start/aea1b6ff-c52e-41b6-9b6a-b682fab4", ""),
    ("convenios", "Unimed Vale Novo Paulista","link", "https://www.appsheet.com/start/43a266f7-0826-4809-8b21-bbcb9866", ""),
    ("convenios", "Vale Saúde",               "link", "https://www.appsheet.com/start/c69a51ea-6853-44fa-a39b-c1d70c47", ""),
    ("convenios", "Venda Antecipada",         "link", "https://www.appsheet.com/start/388a4e85-b7d6-41bb-bd6a-d3a10e51", ""),
    ("convenios", "Vida Class",               "link", "https://www.appsheet.com/start/27edece2-a613-47e6-bdf6-8392a332", ""),

    # VALORES CONSULTA
    ("valores-consulta", "Tabela de Valores",                   "link", "https://www.appsheet.com/start/4818d9e9-fdc9-49d0-b1ce-fcec5f9f", "Valores por especialidade"),
    ("valores-consulta", "Valores Funcionários e Especial",     "link", "https://www.appsheet.com/start/648c77f6-7b0e-40d4-9a9c-1dec2cd5", ""),
    ("valores-consulta", "Venda Antecipada",                    "link", "https://www.appsheet.com/start/388a4e85-b7d6-41bb-bd6a-d3a10e51", ""),

    # EXAMES
    ("exames", "Tabela de Exames",   "link", "https://www.appsheet.com/start/d59161e5-ec1a-4361-b7e4-972fbbe4", "Tabela geral de exames"),
    ("exames", "Preparo de Exames",  "link", "https://www.appsheet.com/start/a09a6c6d-d3c3-4b0c-8102-511f1663", "Orientações de preparo"),
    ("exames", "Códigos de Lançamento","link","https://www.appsheet.com/start/d95d5910-0f08-465c-a3bf-33341701", ""),

    # PROCEDIMENTOS DERMATO
    ("procedimentos-dermato", "Procedimentos Dermatologia", "link", "https://www.appsheet.com/start/1b22bcd7-6511-42da-ba53-439b5432", "Tabela de procedimentos"),
    ("procedimentos-dermato", "Pacotes",                    "link", "https://www.appsheet.com/start/1b22bcd7-6511-42da-ba53-439b5432", "Pacotes de procedimentos"),

    # FORMAS DE PAGAMENTO
    ("formas-pagamento", "Formas de Pagamento", "link", "https://www.appsheet.com/start/c7616d47-e7a9-4800-ab09-e6857f5f", ""),

    # TELEFONES
    ("telefones", "Ramais e Telefones Úteis", "text", "", ""),

    # RAMAIS
    ("ramais", "Ramais / E-mails", "link", "https://info.medsel.freeddns.org", "Planilha de ramais e e-mails"),

    # PRAZO DE RETORNO
    ("prazo-retorno", "Prazo de Retorno por Especialidade", "text", "", ""),

    # FORMULÁRIOS
    ("formularios", "Formulários Gerais", "link", "https://www.appsheet.com/start/2211528a-511d-4734-a4b6-7ea5730e", ""),
    ("formularios", "Cadastro Repasse",   "link", "https://www.appsheet.com/start/388a4e85-b7d6-41bb-bd6a-d3a10e51", ""),
    ("formularios", "Totem de Senhas",    "link", "https://www.appsheet.com/start/2dc531e1-6b93-4961-a624-dc32e656", ""),
    ("formularios", "Requisições Sistema","link", "https://img.medsel.freeddns.org/ui/app/#/", ""),

    # PARCERIAS
    ("parcerias", "Aussel",              "link", "https://www.appsheet.com/start/4dc16e2a-8d87-4bb3-b339-5a9892b1", ""),
    ("parcerias", "Arlindo Gusmão",      "link", "https://www.appsheet.com/start/db8072a0-6f95-474e-9165-986f025f", ""),
    ("parcerias", "Parceiros (lista)",   "link", "https://docs.google.com/spreadsheets/d/1Ls", "Planilha geral de parceiros"),
    ("parcerias", "Endovale",            "link", "https://www.appsheet.com/start/db4cf126-e422-4d72-ac5a-434cd0ab", ""),
    ("parcerias", "Sonavi",              "link", "https://www.appsheet.com/start/91167664-48f6-4d0f-9227-ddf796ea", ""),
    ("parcerias", "MDImagem",            "link", "https://www.appsheet.com/start/1e044ae1-025c-4d79-b3e8-6b555bcd", ""),
    ("parcerias", "Tomovale",            "link", "https://www.appsheet.com/start/842fd9bd-3501-4e52-bfb4-ccf74d23", ""),
    ("parcerias", "Neurovitta",          "link", "https://www.appsheet.com/start/506afd2e-1316-4600-b5e5-b6081599", ""),
    ("parcerias", "Phoccus Fisioterapia","link", "https://www.appsheet.com/start/f863b8e3-aef3-4e24-a47f-fd9fd638", ""),

    # FERRAMENTAS
    ("ferramentas", "Requisições Sistema", "link", "https://img.medsel.freeddns.org/ui/app/#/", "Sistema interno"),
    ("ferramentas", "Proquality",          "link", "https://www.appsheet.com/start/7bd83f58-5b4d-4f77-94cd-3ec3d682", ""),
    ("ferramentas", "Totem de Senhas",     "link", "https://www.appsheet.com/start/2dc531e1-6b93-4961-a624-dc32e656", ""),
]


def seed_database(db):
    """Run only if database is empty."""
    if db.query(User).count() > 0:
        return

    # Admin user
    admin = User(
        username="admin",
        name="Administrador",
        password=hash_password("medsel2024"),
        role="admin",
    )
    db.add(admin)

    # Viewer user
    viewer = User(
        username="atendente",
        name="Atendente",
        password=hash_password("atende123"),
        role="viewer",
    )
    db.add(viewer)
    db.flush()

    # Sections
    section_map = {}
    for i, s in enumerate(SECTIONS):
        sec = Section(slug=s["slug"], name=s["name"], icon=s["icon"], order=s["order"])
        db.add(sec)
        db.flush()
        section_map[s["slug"]] = sec.id

    # Items
    slug_counter = {}
    for order_idx, (sec_slug, title, kind, url, desc) in enumerate(ITEMS):
        sec_id = section_map.get(sec_slug)
        if not sec_id:
            continue
        base_slug = slugify(title)
        key = f"{sec_slug}/{base_slug}"
        slug_counter[key] = slug_counter.get(key, 0) + 1
        final_slug = base_slug if slug_counter[key] == 1 else f"{base_slug}-{slug_counter[key]}"

        item = Item(
            section_id=sec_id,
            title=title,
            slug=final_slug,
            kind=kind,
            url=url,
            description=desc,
            order=order_idx,
        )
        db.add(item)

    db.commit()
