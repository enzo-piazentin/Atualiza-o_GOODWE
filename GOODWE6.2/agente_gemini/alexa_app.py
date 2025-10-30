from flask import Flask, request, jsonify
from main import ia
import json
from datetime import datetime
import random

app = Flask(__name__)

@app.route("/", methods=["POST"])
def alexa_skill():
    try:
        data = request.get_json(force=True)
        print("\n=== REQUISIÇÃO RECEBIDA ===")
        print(json.dumps(data, indent=4, ensure_ascii=False))

        if not data or "request" not in data:
            return jsonify({"error": "Requisição inválida"}), 400

        req_type = data["request"].get("type", "")

        # Quando a skill é iniciada
        if req_type == "LaunchRequest":
            return build_response("Olá! Eu sou o assistente GoodWe. Posso te dizer o clima, o nível da bateria do carro ou sua geração solar.")

        # Quando o usuário pede algo
        elif req_type == "IntentRequest":
            intent = data["request"]["intent"]["name"]
            print(f"→ Intent recebida: {intent}")

            resposta = "Desculpe, não entendi o que você quis dizer."

            # 1️⃣ CLIMA
            if intent == "GetWeatherIntent":
                city = data["request"]["intent"]["slots"].get("city", {}).get("value", "")
                if city:
                    resposta = ia(f"previsão do tempo em {city}")
                else:
                    resposta = ia("previsão do tempo")

            # 2️⃣ BATERIA
            elif intent == "GetBatteryIntent":
                bateria = random.randint(40, 100)
                resposta = f"A bateria do seu carro está atualmente com {bateria}%. Deseja iniciar o carregamento?"

            # 3️⃣ INICIAR CARREGAMENTO
            elif intent == "ChargeCarIntent":
                resposta = "Iniciando o carregamento do carro. Ele deve estar totalmente carregado em aproximadamente 2 horas."

            # 4️⃣ PRODUÇÃO SOLAR
            elif intent == "GetProductionIntent":
                producao = round(random.uniform(3.0, 5.5), 2)
                resposta = f"Seu sistema solar está gerando {producao} kilowatts agora. Deseja continuar usando energia solar?"

            # 5️⃣ TROCAR FONTE
            elif intent == "SwitchSourceIntent":
                resposta = "Ok! Alterando a fonte de energia conforme solicitado."

            # 6️⃣ AJUDA
            elif intent == "AMAZON.HelpIntent":
                resposta = "Você pode perguntar: 'Qual a bateria do carro?', 'Qual a produção solar?' ou 'Qual o clima em São Paulo?'."

            # 7️⃣ PARAR OU CANCELAR
            elif intent in ["AMAZON.StopIntent", "AMAZON.CancelIntent"]:
                resposta = "Até logo!"

            # Salva resposta para o Streamlit
            salvar_resposta_alexa(resposta)
            return build_response(resposta)

        elif req_type == "SessionEndedRequest":
            return jsonify({"version": "1.0"})

        else:
            return build_response("Desculpe, não consegui processar o seu pedido.")

    except Exception as e:
        print("⚠️ ERRO INTERNO:", e)
        return build_response("Ops, ocorreu um erro interno na skill. Tente novamente em alguns segundos.")


def build_response(text):
    return jsonify({
        "version": "1.0",
        "response": {
            "outputSpeech": {
                "type": "PlainText",
                "text": text
            },
            "shouldEndSession": False
        }
    })


def salvar_resposta_alexa(mensagem):
    with open("ultima_resposta.json", "w", encoding="utf-8") as f:
        json.dump({
            "hora": datetime.now().strftime("%H:%M:%S"),
            "mensagem": mensagem
        }, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    app.run(port=5000)
