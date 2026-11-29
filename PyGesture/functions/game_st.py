import random
import functions.text as FunText
import IA.IA_groq as funIAgroq
from cvzone.HandTrackingModule import HandDetector

jogada_IA = "N/D"
lista = ["N/D"]
ganhador = ""
escolhidos = [{
    "usuario": "N/D",
    "IA": "N/D",
    "resultado": "N/D"
}]

def game(project):
    global jogada_IA
    global ganhador

    if project.hands:
        p_dedos = [project.hands[0]["lmList"][i][1] for i in [8, 12, 16, 20]]
        m_dedos = [project.hands[0]["lmList"][i][1] for i in [6, 10, 14, 18]]
        escolhido = max(lista, key=lista.count)

        if project.contador < 100:

            if all(m < p for m, p in zip(m_dedos, p_dedos)):
                lista.append("pedra")

            elif all(m > p for m, p in zip(m_dedos, p_dedos)):
                lista.append("papel")

            elif (all(m > p for m, p in zip(m_dedos[:2], p_dedos[:2])) and
                all(m < p for m, p in zip(m_dedos[2:], p_dedos[2:]))):
                lista.append("tesoura")

            FunText.tela_texto(f"{escolhido} {lista.count(escolhido) / len(lista) * 100 :.0f}%", project)

        else:
            FunText.tela_texto(f"{escolhido} {lista.count(escolhido) / len(lista) * 100 :.0f}%", project)

            if project.contador == 100:
                jogada_IA = funIAgroq.perguntar(f"Jogada anteriores: {escolhidos}")

                if jogada_IA not in ["pedra", "papel", "tesoura"]:
                    jogada_IA = random.choice(["pedra", "papel", "tesoura"])

                if (escolhido == jogada_IA) or (jogada_IA not in ["pedra", "papel", "tesoura"]):
                    escolhidos.append({
                            "usuario": f"{escolhido}",
                            "IA": f"{jogada_IA}",
                            "resultado": "empate"
                        })
                    ganhador = "empate"

                elif (escolhido == "pedra" and "tesoura" in jogada_IA) or \
                    (escolhido == "papel" and "pedra" in jogada_IA) or \
                    (escolhido == "tesoura" and "papel" in jogada_IA):
                    escolhidos.append({
                            "usuario": f"{escolhido}",
                            "IA": f"{jogada_IA}",
                            "resultado": "usuario venceu"
                        })
                    ganhador = "usuario"

                else:
                    escolhidos.append({
                            "usuario": f"{escolhido}",
                            "IA": f"{jogada_IA}",
                            "resultado": "IA venceu"
                        })
                    ganhador = "IA"

            if ganhador == "IA":
                FunText.tela_texto(f"DERROTA!", project)
            elif ganhador == "usuario":
                FunText.tela_texto(f"VITÓRIA!", project)
            else:
                FunText.tela_texto(f"EMPATE!", project)

            FunText.tela_texto_IA(f"IA: {jogada_IA}", project)

            if project.contador > 180:
                if len(escolhidos) > 5:
                    escolhidos.pop(0)

                lista.clear()
                lista.append("N/D")

                project.contador = 0
                project.play = True
                project.start_game = False