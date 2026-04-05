Como criar e ativar a vm

```bash
# Criar
python -m venv .venv

# Ativar
.venv\Scripts\Activate.ps1

# Setup do programa
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Rodar o programa
python run.py

# Testar healthcheck
curl http://127.0.0.1:5000/

# Testar post formulário email
curl -X POST http://127.0.0.1:5000/api/contact ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"João\",\"email\":\"joao@email.com\",\"phone\":\"14999999999\",\"message\":\"Teste de mensagem\",\"website\":\"\"}"
```

