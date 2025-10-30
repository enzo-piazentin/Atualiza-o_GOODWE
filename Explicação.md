
# 🧠 Projeto Alexa + Flask + Streamlit

## 📘 Descrição

Este projeto integra uma **Skill da Alexa** com um **servidor Flask** e uma **interface Streamlit**.
A Alexa envia requisições HTTP ao Flask, que processa e responde; o Streamlit exibe logs e dados em tempo real.

---

## ⚙️ 1. Requisitos

Antes de iniciar, certifique-se de ter instalado:

* **Python 3.9+**
* **pip** atualizado (`python -m ensurepip --upgrade`)
* **Conta Amazon Developer** → [https://developer.amazon.com/alexa/console/ask](https://developer.amazon.com/alexa/console/ask)
* **Ngrok** (para expor servidor local HTTPS)

Instalar dependências:

```bash
pip install flask streamlit requests
```

---

## 📂 2. Estrutura do Projeto

```
📂 projeto_alexa
 ┣ 📜 app.py              → Código principal do Flask (recebe requisições da Alexa)
 ┣ 📜 app_streamlit.py    → Interface Streamlit (mostra logs/respostas)
 ┣ 📜 README.md
 ┗ 📜 requirements.txt    → (opcional) dependências do projeto
```

---

## 🌐 3. Criar a Skill na Amazon Developer

1. Acesse: [Alexa Developer Console](https://developer.amazon.com/alexa/console/ask)
2. Clique em **Create Skill**
3. **Nome da Skill:** `Meu Assistente`
4. **Idioma:** Português (Brasil)
5. Escolha o modelo **Custom** e o backend **Provision your own**
6. Clique em **Create Skill**

---

## 💬 4. Configurar o Interaction Model

No menu **Build > Interaction Model > JSON Editor**, cole o conteúdo abaixo:

```json
{
  "interactionModel": {
    "languageModel": {
      "invocationName": "meu assistente",
      "intents": [
        {
          "name": "GetWeatherIntent",
          "slots": [
            { "name": "city", "type": "AMAZON.City" }
          ],
          "samples": [
            "qual o tempo em {city}",
            "como está o tempo em {city}",
            "vai chover em {city}"
          ]
        },
        { "name": "AMAZON.HelpIntent", "samples": [] },
        { "name": "AMAZON.CancelIntent", "samples": [] },
        { "name": "AMAZON.StopIntent", "samples": [] },
        { "name": "AMAZON.FallbackIntent", "samples": [] }
      ]
    }
  }
}
```

Depois clique em:

* **Save Model**
* **Build Model**

---

## 🛰️ 5. Expor o Servidor Local com Ngrok

No terminal, dentro da pasta do projeto:

```bash
python app.py
```

Isso iniciará o Flask na porta **5000**.

Em outro terminal:

```bash
ngrok http 5000
```

O ngrok mostrará uma URL como:

```
https://abcd1234.ngrok.io
```

Copie **essa URL** — será usada no próximo passo.

---

## 🔗 6. Configurar o Endpoint na Alexa

1. Vá em **Endpoint** no Alexa Developer Console
2. Selecione **HTTPS**
3. Cole a URL do ngrok (ex: `https://abcd1234.ngrok.io`)
4. Escolha:

   > *My development endpoint is a sub-domain of a domain that has a wildcard certificate from a certificate authority*

Clique em **Save Endpoints**

---

## 🧩 7. Testar a Skill

1. Vá em **Test** no topo da página
2. Ative o modo **Development**
3. No simulador, digite:

   ```
   abrir meu assistente
   ```

   ou

   ```
   qual o tempo em São Paulo
   ```
4. Veja a resposta no console e no terminal do Flask

---

## 🖥️ 8. Rodar o Streamlit (Interface Visual)

Em outro terminal:

```bash
streamlit run app_streamlit.py
```

Abra o link (geralmente `http://localhost:8501`)
A interface mostrará logs e resultados das interações com a Alexa.

---

## 🪲 9. Dicas de Debug

* **Erro `'slots'`:** ocorre quando o `request.type` não é `"IntentRequest"`.

  ```python
  if data['request']['type'] == 'IntentRequest':
      # acessar slots aqui
  ```
* **Ver JSON recebido:**

  ```python
  import json
  print(json.dumps(data, indent=2, ensure_ascii=False))
  ```
* **Alexa não responde?**

  * Verifique se o ngrok ainda está ativo
  * Certifique-se de que o Flask está rodando sem erros

---

## 🧱 10. Encerrar Tudo

Para finalizar os processos:

```bash
CTRL + C   # no terminal do Flask
CTRL + C   # no terminal do ngrok
CTRL + C   # no terminal do Streamlit
```

---

Quer que eu adicione o **bloco de código Flask completo** (o `app.py`) no final do README também? Assim o arquivo já fica pronto pra rodar só copiando e colando.
