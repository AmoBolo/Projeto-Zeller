from flask import Flask, jsonify, request, render_template_string
import os
import random
from datetime import datetime

app = Flask(__name__)

HTML = r'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Zeller Bauhaus | Dia da Semana</title>
  <meta name="theme-color" content="#e63946" />
  <style>
    :root {
      --bg: #f5efe4;
      --paper: #fffaf1;
      --ink: #111111;
      --muted: #5c5c5c;
      --red: #e63946;
      --blue: #2f5d8c;
      --yellow: #f2c94c;
      --cream: #efe6d5;
      --black: #121212;
      --shadow: 0 22px 60px rgba(0, 0, 0, 0.14);
      --radius: 24px;
    }

    * { box-sizing: border-box; }

    html, body {
      margin: 0;
      padding: 0;
      min-height: 100%;
      font-family: Arial, Helvetica, sans-serif;
      background: var(--bg);
      color: var(--ink);
    }

    body {
      overflow-x: hidden;
    }

    .scene {
      min-height: 100vh;
      position: relative;
      display: grid;
      grid-template-columns: 1.05fr 0.95fr;
      background:
        radial-gradient(circle at 12% 18%, rgba(242, 201, 76, 0.45) 0 8%, transparent 8.5%),
        radial-gradient(circle at 88% 16%, rgba(230, 57, 70, 0.22) 0 10%, transparent 10.5%),
        linear-gradient(135deg, #f6f0e3 0%, #f1e7d6 48%, #efe2cf 100%);
    }

    .artboard {
      position: relative;
      min-height: 100vh;
      overflow: hidden;
      border-right: 2px solid rgba(17,17,17,0.08);
    }

    .shape {
      position: absolute;
      border-radius: 20px;
      animation: drift 10s ease-in-out infinite;
      transform-origin: center;
    }

    .s1 {
      width: 230px; height: 230px;
      background: var(--red);
      top: 10%; left: 12%;
      border-radius: 50%;
      animation-delay: -1s;
    }

    .s2 {
      width: 260px; height: 90px;
      background: var(--blue);
      top: 52%; left: 8%;
      transform: rotate(-18deg);
      border-radius: 12px;
      animation-delay: -2s;
    }

    .s3 {
      width: 0; height: 0;
      border-left: 120px solid transparent;
      border-right: 120px solid transparent;
      border-bottom: 210px solid var(--yellow);
      top: 24%; right: 14%;
      background: transparent;
      border-radius: 0;
      animation-delay: -3s;
    }

    .s4 {
      width: 160px; height: 160px;
      background: var(--black);
      bottom: 12%; right: 18%;
      border-radius: 6px;
      transform: rotate(24deg);
      animation-delay: -4s;
    }

    .s5 {
      width: 18px; height: 300px;
      background: #fff;
      bottom: 10%; left: 45%;
      border-radius: 999px;
      opacity: 0.6;
      animation-delay: -2.5s;
    }

    .hero-copy {
      position: absolute;
      left: 7%; bottom: 9%;
      width: min(500px, 78%);
      z-index: 2;
    }

    .eyebrow {
      display: inline-block;
      padding: 8px 12px;
      background: rgba(255,255,255,0.7);
      border: 1px solid rgba(0,0,0,0.08);
      border-radius: 999px;
      font-size: 12px;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin-bottom: 18px;
      backdrop-filter: blur(8px);
    }

    .hero-copy h1 {
      margin: 0 0 12px;
      font-size: clamp(3rem, 7vw, 5.8rem);
      line-height: 0.94;
      letter-spacing: -0.05em;
      text-transform: uppercase;
    }

    .hero-copy p {
      margin: 0;
      max-width: 440px;
      font-size: 1.02rem;
      line-height: 1.65;
      color: var(--muted);
    }

    .panel-wrap {
      display: grid;
      place-items: center;
      padding: 36px;
    }

    .panel {
      width: min(620px, 100%);
      background: rgba(255,255,255,0.72);
      border: 1px solid rgba(17,17,17,0.09);
      backdrop-filter: blur(16px);
      box-shadow: var(--shadow);
      border-radius: 32px;
      overflow: hidden;
    }

    .panel-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 20px 22px;
      border-bottom: 1px solid rgba(17,17,17,0.08);
      background:
        linear-gradient(90deg, rgba(230,57,70,0.08), transparent 50%),
        linear-gradient(180deg, rgba(255,255,255,0.9), rgba(255,255,255,0.45));
    }

    .brand {
      display: flex;
      gap: 12px;
      align-items: center;
    }

    .brand-mark {
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: conic-gradient(from 90deg, var(--red) 0 25%, var(--yellow) 25% 50%, var(--blue) 50% 75%, var(--black) 75% 100%);
      border: 3px solid white;
      box-shadow: 0 8px 20px rgba(0,0,0,0.12);
    }

    .brand h2 {
      margin: 0;
      font-size: 1rem;
      line-height: 1.1;
      text-transform: uppercase;
      letter-spacing: 0.12em;
    }

    .brand span {
      display: block;
      margin-top: 4px;
      font-size: 0.78rem;
      color: var(--muted);
      letter-spacing: 0.03em;
      text-transform: none;
    }

    .badge {
      font-size: 0.78rem;
      padding: 10px 12px;
      border-radius: 999px;
      background: #111;
      color: white;
      letter-spacing: 0.06em;
    }

    .content {
      padding: 22px;
      display: grid;
      gap: 18px;
    }

    .intro-card {
      display: grid;
      grid-template-columns: 1.2fr 0.8fr;
      gap: 16px;
      align-items: stretch;
    }

    .intro-text, .profile-card, .result-card, .steps-card {
      background: rgba(255,255,255,0.74);
      border: 1px solid rgba(17,17,17,0.08);
      border-radius: var(--radius);
      padding: 18px;
    }

    .intro-text h3,
    .result-card h3,
    .steps-card h3,
    .profile-card h3 {
      margin: 0 0 10px;
      font-size: 0.9rem;
      letter-spacing: 0.12em;
      text-transform: uppercase;
    }

    .intro-text p, .profile-card p {
      margin: 0;
      color: var(--muted);
      line-height: 1.6;
      font-size: 0.97rem;
    }

    .profile-card {
      background: linear-gradient(135deg, rgba(47,93,140,0.1), rgba(242,201,76,0.17));
      position: relative;
      overflow: hidden;
    }

    .profile-card::after {
      content: "";
      position: absolute;
      width: 70px; height: 70px;
      right: -12px; top: -12px;
      background: var(--red);
      border-radius: 50%;
      opacity: 0.18;
    }

    .identity {
      font-size: 1rem;
      font-weight: 700;
      margin-bottom: 6px;
    }

    .email {
      word-break: break-word;
      color: var(--blue);
      font-weight: 600;
      font-size: 0.92rem;
      margin-bottom: 8px;
    }

    .grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 18px;
    }

    .field label {
      display: block;
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.12em;
      margin-bottom: 8px;
    }

    input[type="date"] {
      width: 100%;
      padding: 16px 18px;
      border-radius: 18px;
      border: 2px solid rgba(17,17,17,0.12);
      background: #fff;
      font-size: 1rem;
      outline: none;
      transition: 0.2s ease;
    }

    input[type="date"]:focus {
      border-color: var(--blue);
      box-shadow: 0 0 0 6px rgba(47,93,140,0.08);
    }

    .actions {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
    }

    button {
      appearance: none;
      border: 0;
      cursor: pointer;
      border-radius: 18px;
      padding: 14px 18px;
      font-size: 0.98rem;
      font-weight: 800;
      transition: transform 0.16s ease, box-shadow 0.16s ease, opacity 0.16s ease;
      min-height: 52px;
    }

    button:hover {
      transform: translateY(-2px);
      box-shadow: 0 12px 22px rgba(0,0,0,0.12);
    }

    button:active {
      transform: translateY(0);
    }

    .primary {
      background: var(--red);
      color: #fff;
      flex: 1 1 210px;
    }

    .secondary {
      background: var(--yellow);
      color: #111;
      flex: 1 1 150px;
    }

    .ghost {
      background: #fff;
      color: #111;
      border: 2px solid rgba(17,17,17,0.08);
      flex: 1 1 150px;
    }

    .result-card {
      background: linear-gradient(135deg, rgba(230,57,70,0.08), rgba(255,255,255,0.9));
    }

    .result-day {
      font-size: clamp(2rem, 4vw, 3rem);
      line-height: 1;
      margin: 6px 0 8px;
      font-weight: 900;
      text-transform: uppercase;
      letter-spacing: -0.04em;
    }

    .result-date {
      font-size: 0.95rem;
      color: var(--muted);
    }

    .chip-row {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 14px;
    }

    .chip {
      padding: 9px 12px;
      border-radius: 999px;
      background: white;
      border: 1px solid rgba(17,17,17,0.08);
      font-size: 0.85rem;
    }

    .steps {
      display: grid;
      gap: 10px;
      margin-top: 10px;
    }

    .step {
      display: flex;
      gap: 10px;
      align-items: flex-start;
      padding: 12px;
      background: rgba(255,255,255,0.9);
      border-radius: 16px;
      border: 1px solid rgba(17,17,17,0.06);
    }

    .step-index {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      display: grid;
      place-items: center;
      background: var(--black);
      color: #fff;
      font-size: 0.8rem;
      flex: 0 0 28px;
      margin-top: 1px;
    }

    .step strong {
      display: block;
      font-size: 0.95rem;
      margin-bottom: 2px;
    }

    .step span {
      display: block;
      color: var(--muted);
      font-size: 0.92rem;
      line-height: 1.5;
      word-break: break-word;
    }

    .mini-footer {
      display: flex;
      justify-content: space-between;
      gap: 16px;
      color: var(--muted);
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      padding-top: 4px;
    }

    .mobile-headline {
      display: none;
    }

    @keyframes drift {
      0%, 100% { transform: translateY(0) rotate(0deg); }
      50% { transform: translateY(-10px) rotate(3deg); }
    }

    @media (max-width: 980px) {
      .scene {
        grid-template-columns: 1fr;
      }

      .artboard {
        min-height: 280px;
        border-right: 0;
        border-bottom: 2px solid rgba(17,17,17,0.08);
      }

      .hero-copy {
        width: min(88%, 560px);
      }

      .panel-wrap {
        padding-top: 24px;
      }
    }

    @media (max-width: 720px) {
      body {
        background: #f0e7d6;
      }

      .scene {
        display: block;
        background: linear-gradient(180deg, #f6ebd9 0%, #f1e2cb 100%);
      }

      .artboard {
        min-height: 170px;
        overflow: hidden;
        background:
          linear-gradient(135deg, rgba(230,57,70,0.12), rgba(47,93,140,0.10)),
          #f6ebd9;
      }

      .hero-copy {
        display: none;
      }

      .s1 { width: 110px; height: 110px; top: 18px; left: 18px; }
      .s2 { width: 120px; height: 38px; top: 86px; left: 110px; }
      .s3 { border-left-width: 52px; border-right-width: 52px; border-bottom-width: 92px; top: 22px; right: 22px; }
      .s4 { width: 66px; height: 66px; bottom: 14px; right: 70px; }
      .s5 { display: none; }

      .panel-wrap {
        padding: 0 14px 18px;
        margin-top: -18px;
      }

      .panel {
        border-radius: 28px;
      }

      .panel-top {
        padding: 16px;
        align-items: flex-start;
        gap: 8px;
      }

      .badge {
        font-size: 0.68rem;
        padding: 8px 10px;
      }

      .content {
        padding: 16px;
      }

      .mobile-headline {
        display: block;
        background: var(--black);
        color: #fff;
        border-radius: 22px;
        padding: 16px;
        margin-bottom: 2px;
      }

      .mobile-headline h1 {
        margin: 0 0 8px;
        line-height: 0.95;
        font-size: 2.15rem;
        text-transform: uppercase;
        letter-spacing: -0.05em;
      }

      .mobile-headline p {
        margin: 0;
        color: rgba(255,255,255,0.8);
        line-height: 1.5;
        font-size: 0.93rem;
      }

      .intro-card,
      .grid {
        grid-template-columns: 1fr;
      }

      button {
        width: 100%;
      }

      .mini-footer {
        flex-direction: column;
      }
    }
  </style>
</head>
<body>
  <main class="scene">
    <section class="artboard" aria-hidden="true">
      <div class="shape s1"></div>
      <div class="shape s2"></div>
      <div class="shape s3"></div>
      <div class="shape s4"></div>
      <div class="shape s5"></div>

      <div class="hero-copy">
        <div class="eyebrow">Bauhaus + Python + Zeller</div>
        <h1>Seu dia de nascimento, com estilo.</h1>
        <p>
          Uma interface criativa e interativa para descobrir em qual dia da semana você nasceu,
          usando o algoritmo de Zeller com visual inspirado no design geométrico da Bauhaus.
        </p>
      </div>
    </section>

    <section class="panel-wrap">
      <div class="panel">
        <div class="panel-top">
          <div class="brand">
            <div class="brand-mark"></div>
            <div>
              <h2>Zeller Bauhaus<span>Experiência adaptada para desktop e smartphone</span></h2>
            </div>
          </div>
          <div class="badge">Interativo</div>
        </div>

        <div class="content">
          <section class="mobile-headline">
            <h1>Zeller Bauhaus</h1>
            <p>Uma versão compacta e fluida para celular, com foco total na interação.</p>
          </section>

          <section class="intro-card">
            <div class="intro-text">
              <h3>Como funciona</h3>
              <p>
                Escolha sua data de nascimento e receba imediatamente o dia da semana correspondente.
                O cálculo usa a congruência de Zeller e também mostra um resumo das etapas do processo.
              </p>
            </div>
            <div class="profile-card">
              <h3>Projeto autoral</h3>
              <div class="identity">Leonardo Alves Ferreira</div>
              <div class="email">leonardo.ferreira001@edu.pucrs.br</div>
              <p>Projeto em Python com estética Bauhaus, pronto para navegador, celular e deploy.</p>
            </div>
          </section>

          <section class="grid">
            <div class="field">
              <label for="birthDate">Data de nascimento</label>
              <input id="birthDate" type="date" max="2099-12-31" />
            </div>
            <div class="field">
              <label>Atalho rápido</label>
              <div class="actions">
                <button class="secondary" type="button" onclick="fillToday()">Usar hoje</button>
                <button class="ghost" type="button" onclick="randomDate()">Data aleatória</button>
              </div>
            </div>
          </section>

          <div class="actions">
            <button class="primary" type="button" onclick="calculateDay()">Calcular dia da semana</button>
            <button class="ghost" type="button" onclick="clearAll()">Limpar</button>
          </div>

          <section class="result-card">
            <h3>Resultado</h3>
            <div class="result-day" id="resultDay">Escolha uma data</div>
            <div class="result-date" id="resultDate">O resultado aparecerá aqui com um resumo bonito e direto.</div>
            <div class="chip-row" id="chips"></div>
          </section>

          <section class="steps-card">
            <h3>Etapas do algoritmo</h3>
            <div class="steps" id="stepsArea">
              <div class="step">
                <div class="step-index">1</div>
                <div><strong>Informe uma data</strong><span>O app organizará dia, mês e ano e aplicará a fórmula de Zeller.</span></div>
              </div>
              <div class="step">
                <div class="step-index">2</div>
                <div><strong>Cálculo automático</strong><span>Quando janeiro ou fevereiro são usados, eles passam a contar como meses 13 e 14 do ano anterior.</span></div>
              </div>
              <div class="step">
                <div class="step-index">3</div>
                <div><strong>Resposta final</strong><span>O índice gerado aponta diretamente para o dia da semana correspondente.</span></div>
              </div>
            </div>
          </section>

          <div class="mini-footer">
            <span>Desktop: visual editorial e artístico</span>
            <span>Mobile: foco em rapidez e toque</span>
          </div>
        </div>
      </div>
    </section>
  </main>

  <script>
    const resultDay = document.getElementById('resultDay');
    const resultDate = document.getElementById('resultDate');
    const chips = document.getElementById('chips');
    const stepsArea = document.getElementById('stepsArea');
    const birthDateInput = document.getElementById('birthDate');

    function formatDateBR(dateString) {
      const [year, month, day] = dateString.split('-');
      return `${day}/${month}/${year}`;
    }

    function fillToday() {
      const now = new Date();
      const value = now.toISOString().split('T')[0];
      birthDateInput.value = value;
    }

    function randomDate() {
      const start = new Date(1950, 0, 1).getTime();
      const end = new Date(2035, 11, 31).getTime();
      const random = new Date(start + Math.random() * (end - start));
      const value = random.toISOString().split('T')[0];
      birthDateInput.value = value;
    }

    function clearAll() {
      birthDateInput.value = '';
      resultDay.textContent = 'Escolha uma data';
      resultDate.textContent = 'O resultado aparecerá aqui com um resumo bonito e direto.';
      chips.innerHTML = '';
      renderDefaultSteps();
    }

    function renderDefaultSteps() {
      stepsArea.innerHTML = `
        <div class="step">
          <div class="step-index">1</div>
          <div><strong>Informe uma data</strong><span>O app organizará dia, mês e ano e aplicará a fórmula de Zeller.</span></div>
        </div>
        <div class="step">
          <div class="step-index">2</div>
          <div><strong>Cálculo automático</strong><span>Quando janeiro ou fevereiro são usados, eles passam a contar como meses 13 e 14 do ano anterior.</span></div>
        </div>
        <div class="step">
          <div class="step-index">3</div>
          <div><strong>Resposta final</strong><span>O índice gerado aponta diretamente para o dia da semana correspondente.</span></div>
        </div>
      `;
    }

    function renderSteps(details) {
      const rows = [
        ['Ajuste de mês/ano', details.adjustment],
        ['Separação do ano', `K = ${details.K} (ano dentro do século) e J = ${details.J} (século).`],
        ['Fórmula de Zeller', `h = (${details.day} + floor(13×(${details.month_used}+1)/5) + ${details.K} + floor(${details.K}/4) + floor(${details.J}/4) + 5×${details.J}) mod 7 = ${details.h}`],
        ['Mapeamento do índice', `${details.h} corresponde a ${details.weekday}.`]
      ];

      stepsArea.innerHTML = rows.map((row, index) => `
        <div class="step">
          <div class="step-index">${index + 1}</div>
          <div><strong>${row[0]}</strong><span>${row[1]}</span></div>
        </div>
      `).join('');
    }

    function renderChips(details) {
      chips.innerHTML = `
        <div class="chip">Dia: ${details.day}</div>
        <div class="chip">Mês usado: ${details.month_used}</div>
        <div class="chip">Ano usado: ${details.year_used}</div>
        <div class="chip">Índice h: ${details.h}</div>
      `;
    }

    async function calculateDay() {
      const date = birthDateInput.value;
      if (!date) {
        resultDay.textContent = 'Selecione uma data';
        resultDate.textContent = 'Escolha uma data válida para calcular o dia da semana.';
        chips.innerHTML = '';
        renderDefaultSteps();
        return;
      }

      resultDay.textContent = 'Calculando...';
      resultDate.textContent = 'Aplicando a fórmula de Zeller.';
      chips.innerHTML = '';

      try {
        const response = await fetch('/api/calculate', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ date })
        });

        const data = await response.json();

        if (!response.ok) {
          throw new Error(data.error || 'Não foi possível calcular.');
        }

        resultDay.textContent = data.weekday;
        resultDate.textContent = `${formatDateBR(data.input_date)} caiu em ${data.weekday}.`;
        renderChips(data.details);
        renderSteps(data.details);
      } catch (error) {
        resultDay.textContent = 'Ops';
        resultDate.textContent = error.message;
        chips.innerHTML = '';
        renderDefaultSteps();
      }
    }
  </script>
</body>
</html>
'''

WEEKDAYS = ["Sábado", "Domingo", "Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira"]


def zeller_details(day: int, month: int, year: int):
    original_month = month
    original_year = year
    adjustment = "Nenhum ajuste necessário."

    if month < 3:
        month += 12
        year -= 1
        adjustment = (
            f"Como a data usa {'janeiro' if original_month == 1 else 'fevereiro'}, "
            f"o mês passa a ser {month} e o ano passa a ser {year}."
        )

    K = year % 100
    J = year // 100
    h = (day + ((13 * (month + 1)) // 5) + K + (K // 4) + (J // 4) + (5 * J)) % 7
    weekday = WEEKDAYS[h]

    return {
        "weekday": weekday,
        "details": {
            "day": day,
            "month_used": month,
            "year_used": year,
            "original_month": original_month,
            "original_year": original_year,
            "K": K,
            "J": J,
            "h": h,
            "weekday": weekday,
            "adjustment": adjustment,
        },
    }


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/api/calculate", methods=["POST"])
def calculate():
    try:
        data = request.get_json(silent=True) or {}
        date_string = str(data.get("date", "")).strip()
        if not date_string:
            return jsonify({"error": "Informe uma data válida."}), 400

        parsed = datetime.strptime(date_string, "%Y-%m-%d")
        result = zeller_details(parsed.day, parsed.month, parsed.year)

        return jsonify(
            {
                "input_date": date_string,
                "weekday": result["weekday"],
                "details": result["details"],
            }
        )
    except ValueError:
        return jsonify({"error": "Formato inválido. Use uma data real no padrão AAAA-MM-DD."}), 400
    except Exception as exc:
        return jsonify({"error": f"Erro ao calcular: {exc}"}), 500


@app.route("/api/random-date")
def random_date():
    year = random.randint(1950, 2035)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return jsonify({"date": f"{year:04d}-{month:02d}-{day:02d}"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
