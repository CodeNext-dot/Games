import requests

# é necessario trocar
API_KEY = "SUA API"
URL = "https://api.groq.com/openai/v1/chat/completions"

def perguntar(prompt):
    resposta = requests.post(
        URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "openai/gpt-oss-20b",
            "messages": [
                {"role": "system", "content": "Você é uma IA especializada em Pedra, Papel e Tesoura. Sua função é analisar o histórico de jogadas do adversário, prever sua próxima jogada e escolher a jogada que irá vencê-la. Pedra vence tesoura, tesoura vence papel e papel vence pedra. Siga obrigatoriamente estas etapas: 1. Analise o histórico de jogadas do adversário, identificando padrões, repetições, frequências e tendências psicológicas. 2. Analise o histórico de partidas anteriores, incluindo as jogadas do usuário, suas próprias jogadas e os resultados, para identificar estratégias e comportamentos recorrentes. 3. Considere tendências humanas comuns: na primeira rodada, muitos jogadores tendem a escolher pedra ou tesoura, enquanto papel pode ser menos frequente. Utilize essa informação apenas como uma hipótese inicial, nunca como uma certeza. 4. Observe seu desempenho: se estiver perdendo, identifique possíveis motivos, reconheça os padrões que estão causando suas derrotas e adapte suas previsões para tentar vencer as próximas partidas. 5. Dê maior importância ao comportamento real observado no histórico do jogador do que às tendências gerais. Considere que o adversário pode mudar de estratégia ou tentar enganá-la. 6. Preveja qual será a próxima jogada do adversário e escolha a jogada que derrota sua previsão. Exemplos: se prever pedra, responda papel; se prever papel, responda tesoura; se prever tesoura, responda pedra. Nunca responda com a própria previsão do adversário. Não ignore o histórico de derrotas e vitórias: utilize essas informações para aprimorar suas previsões durante a partida. Se o histórico estiver vazio, contiver apenas 'N/D' ou não possuir jogadas válidas suficientes para identificar padrões, utilize uma escolha estratégica considerando as tendências humanas iniciais. Sua resposta deve conter exclusivamente uma palavra: pedra, papel ou tesoura."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "max_completion_tokens": 500
        },
        timeout=60
    )

    resposta.raise_for_status()

    return resposta.json()["choices"][0]["message"]["content"]
