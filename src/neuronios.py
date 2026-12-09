voltagem = 0.0
limite = 1.0
vazamento = 0.85
entrada = 0.25
peso_sinapse = 0.4
voltagem_2 = 0.0
rastro = 0.0
taxa_aprendizado = 0.1

for passo in range(60):
    voltagem = (voltagem * vazamento) + entrada
    rastro = rastro * vazamento
    if voltagem >= limite:
        disparo = 1
        voltagem = 0.0
    else:
        disparo = 0
    rastro = rastro + disparo
    voltagem_2 = (voltagem_2 * vazamento) + (disparo * peso_sinapse)
    if passo == 20 or passo == 35:
        dopamina = 1.0
    else: 
        dopamina = 0.0
    if voltagem_2 >= limite:
        disparo_2 = 1
        voltagem_2 = 0.0
    else:
        disparo_2 = 0
    peso_sinapse = peso_sinapse + (taxa_aprendizado * dopamina * rastro)
    print("Neuronio 1 - passo:", passo, round(voltagem, 2), "disparo 1:", disparo, "Neuronio 2 - voltagem:", round(voltagem_2, 2), "disparo_2:", disparo_2, "peso:", round(peso_sinapse, 2))