from gpt_folder_tree import create_tree, dry_run, parse_tree

gpt_ascii_text = """
backend/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py               
│   ├── core/
│   │   ├── __init__.py
│   │   ├── security.py
│   │   ├── exceptions.py
│   │   ├── logging.py
│   │   └── middleware.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── router.py                 
│   │   ├── schemas.py
│   │   ├── dependencies.py
│   │   └── service.py
│   ├── users/
│   │   ├── __init__.py
│   │   ├── router.py                 
│   │   ├── schemas.py
│   │   ├── models.py                 
│   │   └── service.py
│   ├── admin/
│   │   ├── __init__.py
│   │   ├── router.py                 
│   │   ├── schemas.py
│   │   └── service.py                
│   ├── mcqs/
│   │   ├── __init__.py
│   │   ├── router.py
│   │   ├── schemas.py
│   │   ├── models.py
│   │   └── service.py
│   ├── performance/
│   │   ├── __init__.py
│   │   ├── router.py
│   │   ├── schemas.py
│   │   ├── models.py
│   │   └── service.py
│   └── common/
│       ├── __init__.py
│       └── utils.py
├── scripts/
│   ├── __init__.py
│   ├── load_data.py
│   ├── create_superuser.py           
├── tests/
├── data/
│   ├── mcqs.json
│   └── users.json
├── logs/
├── .env
├── .env.example
├── requirements.txt
├── Dockerfile
└── railway.toml
"""

tree = parse_tree(gpt_ascii_text)

dry_run(tree)

create_tree(tree)