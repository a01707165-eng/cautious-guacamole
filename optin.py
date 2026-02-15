from flask import Flask, request, render_template_string
import sqlite3
from datetime import datetime

app = Flask(__name__)

DB_PATH = "optins.db"

# =========================
# DB: crea tabla si no existe
# =========================
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS optins (
            telefono       TEXT PRIMARY KEY,
            nombre_completo TEXT NOT NULL,
            correo          TEXT NOT NULL,
            nombre_negocio  TEXT,
            descripcion     TEXT,
            fecha           TEXT,
            consentido      INTEGER
        )
    """)
    conn.commit()
    conn.close()

init_db()

# =========================
# Estilo AK COOL (simple + pro)
# =========================
AKCOOL_FORM_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>AK COOL | Opt-in WhatsApp</title>
  <style>
    :root{
      --ak-navy:#0B2D5B;
      --ak-blue:#2864B5;
      --ak-ice:#EAF2FF;
      --ak-text:#10233D;
      --ak-muted:#6B7A90;
      --ak-border: rgba(11,45,91,0.14);
      --ak-shadow: 0 14px 40px rgba(14,38,71,0.12);
      --ak-radius: 20px;
    }

    *{ box-sizing:border-box; }
    body{
      margin:0;
      font-family: system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif;
      background: radial-gradient(1200px 700px at 20% 0%, rgba(40,100,181,0.22), transparent 55%),
                  radial-gradient(900px 600px at 95% 20%, rgba(11,45,91,0.18), transparent 55%),
                  linear-gradient(180deg, #ffffff, #F6F9FF);
      color: var(--ak-text);
      min-height:100vh;
      display:flex;
      align-items:center;
      justify-content:center;
      padding: 22px 14px;
    }

    .wrap{ width:100%; max-width: 720px; }

    .card{
      background:#fff;
      border: 1px solid var(--ak-border);
      border-radius: var(--ak-radius);
      box-shadow: var(--ak-shadow);
      overflow:hidden;
    }

    .header{
      padding: 22px 22px 16px 22px;
      background: linear-gradient(120deg, rgba(11,45,91,0.95), rgba(40,100,181,0.92));
      color:#fff;
    }

    .brand{
      display:flex;
      align-items:center;
      gap:12px;
      margin-bottom: 10px;
    }

    .logo{
      width:42px; height:42px;
      border-radius: 14px;
      background: rgba(255,255,255,0.14);
      border: 1px solid rgba(255,255,255,0.20);
      display:flex;
      align-items:center;
      justify-content:center;
      font-weight:800;
      letter-spacing:0.5px;
    }

    h1{
      font-size: 22px;
      line-height: 1.15;
      margin: 0;
    }

    .sub{
      margin: 8px 0 0 0;
      color: rgba(255,255,255,0.88);
      font-size: 14px;
      line-height: 1.5;
    }

    .body{
      padding: 18px 22px 22px 22px;
    }

    .note{
      background: var(--ak-ice);
      border: 1px solid rgba(40,100,181,0.25);
      color: var(--ak-text);
      border-radius: 16px;
      padding: 14px 14px;
      font-size: 14px;
      line-height: 1.45;
      margin-bottom: 16px;
    }

    form{ margin:0; }

    .grid{
      display:grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
    }
    @media (max-width: 640px){
      .grid{ grid-template-columns: 1fr; }
      .header{ padding: 20px 18px 14px 18px; }
      .body{ padding: 16px 18px 18px 18px; }
    }

    label{
      display:block;
      font-size: 13px;
      font-weight: 650;
      margin: 0 0 6px 0;
      color: var(--ak-text);
    }

    .field{
      width:100%;
      padding: 12px 12px;
      border-radius: 14px;
      border: 1px solid var(--ak-border);
      outline: none;
      font-size: 15px;
      background:#fff;
      transition: box-shadow .15s ease, border-color .15s ease;
    }
    .field:focus{
      border-color: rgba(40,100,181,0.55);
      box-shadow: 0 0 0 4px rgba(40,100,181,0.14);
    }

    .hint{
      font-size: 12px;
      color: var(--ak-muted);
      margin-top: 6px;
      line-height:1.35;
    }

    .consent{
      display:flex;
      gap: 10px;
      align-items:flex-start;
      margin: 14px 0 16px 0;
      padding: 12px 12px;
      border: 1px dashed rgba(11,45,91,0.25);
      background: rgba(234,242,255,0.55);
      border-radius: 16px;
      font-size: 13px;
      color: var(--ak-text);
      line-height: 1.4;
    }
    .consent input{ margin-top: 3px; transform: scale(1.15); }

    .actions{
      display:flex;
      gap: 12px;
      align-items:center;
      justify-content:space-between;
      flex-wrap:wrap;
    }

    .btn{
      appearance:none;
      border:none;
      cursor:pointer;
      padding: 12px 16px;
      border-radius: 16px;
      font-size: 15px;
      font-weight: 750;
      background: linear-gradient(90deg, var(--ak-blue), #3D7BE0);
      color:#fff;
      box-shadow: 0 10px 24px rgba(40,100,181,0.25);
      transition: transform .06s ease, filter .15s ease;
      width: 100%;
    }
    .btn:hover{ filter: brightness(1.02); }
    .btn:active{ transform: translateY(1px); }

    .footer{
      margin-top: 14px;
      color: var(--ak-muted);
      font-size: 12px;
      line-height: 1.4;
    }

    .success, .error{
      padding: 18px 22px 22px 22px;
    }
    .pill{
      display:inline-block;
      padding: 6px 10px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 750;
      margin-bottom: 10px;
    }
    .pill.ok{
      background: rgba(39,174,96,0.12);
      color: #1E7A44;
      border: 1px solid rgba(39,174,96,0.25);
    }
    .pill.bad{
      background: rgba(231,76,60,0.12);
      color: #9F2B1F;
      border: 1px solid rgba(231,76,60,0.25);
    }
    .title2{
      font-size: 18px;
      margin: 0 0 6px 0;
    }
    .back{
      display:inline-block;
      margin-top: 10px;
      color: var(--ak-blue);
      font-weight: 700;
      text-decoration: none;
    }
    .back:hover{ text-decoration: underline; }
  </style>
</head>

<body>
  <div class="wrap">
    <div class="card">
      <div class="header">
        <div class="brand">
          <div class="logo">AK</div>
          <div>
            <h1>Opt-in WhatsApp</h1>
            <div class="sub">Registro de consentimiento para recibir notificaciones de AK COOL.</div>
          </div>
        </div>
      </div>

      {% if status == "ok" %}
        <div class="success">
          <span class="pill ok">Registrado</span>
          <h2 class="title2">¡Gracias! Tu opt-in quedó guardado ✅</h2>
          <p style="margin:0; color: var(--ak-text); line-height:1.55;">
            A partir de ahora podrás recibir mensajes por WhatsApp de AK COOL. Puedes cancelar en cualquier momento
            enviando <b>STOP</b>.
          </p>
          <a class="back" href="/">Volver al formulario</a>
        </div>
      {% elif status == "error" %}
        <div class="error">
          <span class="pill bad">Error</span>
          <h2 class="title2">No pudimos registrar tu opt-in</h2>
          <p style="margin:0; color: var(--ak-text); line-height:1.55;">
            {{ error_msg }}
          </p>
          <a class="back" href="/">Volver a intentar</a>
        </div>
      {% else %}
        <div class="body">
          <div class="note">
            Al confirmar, aceptas recibir mensajes vía WhatsApp de <b>AK COOL</b>.
            Puedes cancelar en cualquier momento enviando <b>STOP</b>.
          </div>

          <form method="POST" novalidate>
            <div class="grid">
              <div>
                <label for="nombre_completo">Nombre completo</label>
                <input class="field" id="nombre_completo" name="nombre_completo" type="text"
                       required minlength="3" maxlength="120"
                       placeholder="Ej. Juan Perez"
                       value="{{ form_values.nombre_completo | default('') }}">
              </div>

              <div>
                <label for="correo">Correo</label>
                <input class="field" id="correo" name="correo" type="email"
                       required maxlength="160"
                       placeholder="tucorreo@dominio.com"
                       value="{{ form_values.correo | default('') }}">
              </div>
            </div>

            <div style="margin-top:14px;">
              <label for="telefono">Teléfono (con código de país)</label>
              <input class="field" id="telefono" name="telefono" type="tel"
                     pattern="\\+[0-9]{10,15}" required
                     placeholder="+521234567890"
                     value="{{ form_values.telefono | default('') }}">
              <div class="hint">Formato: <b>+</b> y de 10 a 15 dígitos (ej. +521234567890).</div>
            </div>

            <div class="consent">
              <input id="consentido" type="checkbox" name="consentido" required
                     {% if form_values.consentido %}checked{% endif %}>
              <label for="consentido" style="margin:0; font-weight:650;">
                Acepto recibir estos mensajes y he leído la política de privacidad.
              </label>
            </div>

            <div class="actions">
              <input class="btn" type="submit" value="Confirmar opt-in">
            </div>

            <div class="footer">
              Este registro guarda: nombre, correo, teléfono, fecha y consentimiento para auditoría.
            </div>
          </form>
        </div>
      {% endif %}
    </div>
  </div>
</body>
</html>
"""

# =========================
# Helpers: validación simple
# =========================
def is_valid_phone(phone: str) -> bool:
    if not phone or not phone.startswith("+"):
        return False
    digits = phone[1:]
    return digits.isdigit() and 10 <= len(digits) <= 15

def is_valid_email(email: str) -> bool:
    # validación ligera (HTML5 ya filtra bastante); suficiente para opt-in básico
    return bool(email) and ("@" in email) and ("." in email.split("@")[-1])

@app.route("/", methods=["GET", "POST"])
def optin():
    if request.method == "POST":
        nombre_completo = (request.form.get("nombre_completo") or "").strip()
        correo = (request.form.get("correo") or "").strip().lower()
        telefono = (request.form.get("telefono") or "").strip()
        consentido = 1 if "consentido" in request.form else 0

        form_values = {
            "nombre_completo": nombre_completo,
            "correo": correo,
            "telefono": telefono,
            "consentido": bool(consentido),
        }

        if not consentido:
            return render_template_string(
                AKCOOL_FORM_HTML,
                status="error",
                error_msg="Debes aceptar el consentimiento para continuar.",
                form_values=form_values,
            )

        if len(nombre_completo) < 3:
            return render_template_string(
                AKCOOL_FORM_HTML,
                status="error",
                error_msg="Escribe tu nombre completo (mínimo 3 caracteres).",
                form_values=form_values,
            )

        if not is_valid_email(correo):
            return render_template_string(
                AKCOOL_FORM_HTML,
                status="error",
                error_msg="Ingresa un correo válido.",
                form_values=form_values,
            )

        if not is_valid_phone(telefono):
            return render_template_string(
                AKCOOL_FORM_HTML,
                status="error",
                error_msg="Ingresa un teléfono válido en formato internacional (ej. +521234567890).",
                form_values=form_values,
            )

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
            """
            INSERT OR REPLACE INTO optins
              (telefono, nombre_completo, correo, nombre_negocio, descripcion, fecha, consentido)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                telefono,
                nombre_completo,
                correo,
                "AK COOL",
                "Mensajes vía WhatsApp",
                datetime.now().isoformat(),
                1,
            ),
        )
        conn.commit()
        conn.close()

        return render_template_string(AKCOOL_FORM_HTML, status="ok", form_values={})

    # GET
    return render_template_string(AKCOOL_FORM_HTML, status=None, form_values={})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
