# Zeller Bauhaus Upgrade

Projeto em Python + Flask para calcular o dia da semana de uma data com o algoritmo de Zeller.

## Executar localmente

```bash
python -m pip install -r requirements.txt
python app.py
```

Acesse:

```bash
http://127.0.0.1:5000
```

## Deploy no Render

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn app:app
```
