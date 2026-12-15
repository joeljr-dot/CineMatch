# CineMatch — Sistema Inteligente de Recomendação de Filmes

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/joeljr-dot/CineMatch/blob/main/CineMatch.ipynb)

**[Executar o CineMatch no Google Colab](https://colab.research.google.com/github/joeljr-dot/CineMatch/blob/main/CineMatch.ipynb)** · [Ver o notebook no GitHub](CineMatch.ipynb) · [Plano inicial](docs/Plano-inicial.pdf) · [Guia de estudo](docs/CineMatch.pdf)

Você tem 90 minutos livres e quer rir. Como escolher entre cem filmes sem abrir cem fichas? O CineMatch monta uma lista com até cinco sugestões e mostra quais preferências cada uma atende. A nota da estrela vem do público. A barra mede o quanto o filme combina com a busca atual.

O objetivo acadêmico é construir uma recomendação por conteúdo que o estudante consiga explicar, conferir à mão e modificar. O programa usa regras fixas, dispensa treinamento de modelos e funciona sem cadastro, chave de API ou banco de dados.

**Antes do código**, veja o [plano de quatro semanas e o diagrama de classes em Mermaid](docs/planejamento.md). O [plano inicial em PDF](docs/Plano-inicial.pdf) pode ser entregue separadamente. O [caderno acadêmico em PDF](docs/CineMatch.pdf) traz o plano, o cálculo e a preparação para a apresentação. Para ensaiar, abra o [roteiro com quatro sugestões de slides e 21 perguntas respondidas](docs/estudo.md).

## Comece pelo Google Colab

1. Clique em **Abrir no Colab** no topo desta página e selecione **Ambiente de execução → Executar tudo** (Ctrl + F9).
2. Na seção **6. Escolha seu filme**, use o formulário e execute a célula com **Shift + Enter**. A busca inicial já vem configurada para a demonstração dos 90 minutos.
3. Marque a caixa **exigir_idioma** e execute novamente. Só a comédia em português permanece. Para sortear um filme, escolha **Surpreenda-me** no campo **modo**.
4. A seção 5 mostra como a conta é feita. A seção 7 roda os 17 testes. Para guardar suas alterações, use **Arquivo → Salvar uma cópia no Drive**.

O notebook leva uma cópia dos 100 filmes e das classes. Funciona sem instalar pacotes no Colab e sem enviar arquivos adicionais. A versão Streamlit abaixo oferece a interface completa para o navegador. Se editar os dados ou as regras do aplicativo, atualize também as células correspondentes do notebook.

## 1. Como executar no computador do professor

Use Python 3.12 de 64 bits, versão usada na verificação. Baixe o ZIP, extraia todo o conteúdo e abra o terminal na pasta **CineMatch**, a mesma que contém `app.py` e `requirements.txt`. No GitHub, a opção **Code → Download ZIP** também funciona. Não abra o arquivo Python com um clique duplo.

### Windows, com PowerShell ou Prompt de Comando

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

### macOS ou Linux

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Se o Python 3.12 já for a versão padrão, pode usar `python` ou `python3` na primeira linha. Confira com `python --version`. Os comandos usam diretamente o interpretador do ambiente, sem exigir a ativação de scripts.

1. Aguarde a instalação inicial, que requer internet. Se o Streamlit pedir um e-mail, deixe o campo vazio e pressione Enter.
2. Acesse [localhost:8501](http://localhost:8501) se a aba não abrir sozinha. Se a porta estiver ocupada, acrescente `--server.port 8502` ao último comando e abra o endereço indicado.
3. Mantenha o terminal aberto. Para encerrar, pressione **Ctrl+C**. Nas próximas vezes basta o último comando.
4. Sem internet, o catálogo e o cálculo continuam disponíveis. O navegador substitui os pôsteres externos pela foto local da sala de cinema.

Se aparecer `ModuleNotFoundError`, confirme que a instalação e a execução usam o mesmo Python da pasta `.venv`. Se o CSV não abrir, confira o cabeçalho, a codificação UTF-8 e a mensagem da linha com erro.

## 2. Demonstração em menos de dois minutos

1. Em **Hoje quero…**, selecione **Rir**. Em **Gêneros favoritos**, marque **Comédia**.
2. Digite **90** em duração e pressione Enter. Selecione **Português** em idioma original. Deixe o restante em aberto.
3. Abra **Obrigatórios** e marque apenas **Duração máxima**. Feche o menu e clique em **Recomendar filmes**.
4. Compare os dois primeiros cartões. Depois pressione **Surpreenda-me**. Use **Recomendar filmes** para rever a lista ou **Limpar** para começar outra busca.

No catálogo incluído, 12 títulos passam pelo limite. A seleção ordenada é **Minha Mãe É uma Peça**, **Tempos Modernos**, **Toy Story**, **Shrek** e **A Era do Gelo**. Se exigir também o idioma, só a primeira opção permanece. Um limite obrigatório de 10 minutos permite demonstrar a mensagem de busca vazia.

## 3. Arquitetura e leitura do código

| Caminho | Responsabilidade |
|---|---|
| `CineMatch.ipynb` | Notebook independente com explicações, formulário e testes para o Colab. |
| `models.py` | Define `Filme` e `Usuario`, suas validações e as regras de comparação. |
| `catalogo.py` | Carrega e valida o CSV com Pandas, busca por título e filtra por exigências. |
| `recomendador.py` | Calcula os pontos, ordena os títulos, explica as escolhas e faz o sorteio. |
| `app.py` | Constrói a tela em Streamlit e guarda a consulta da sessão. |
| `filmes.csv` | Contém 100 registros de 1927 a 2023, 18 gêneros e 15 idiomas. |
| `assets/` | Contém a folha de estilos e a imagem alternativa da sala de cinema. |
| `.streamlit/config.toml` | Define a aparência escura e as preferências locais da aplicação. |
| `tests/test_cinematch.py` | Exercita as regras sem abrir o navegador. |
| `requirements.txt` | Fixa as versões de Streamlit e Pandas. |
| `docs/` | Guarda o planejamento, o material de estudo e o caderno em PDF. |

### Como os objetos colaboram

1. **Filme** representa uma linha. O decorador `@dataclass(frozen=True)` gera o construtor `__init__` e impede alterações comuns nos campos depois da criação. O método `__post_init__` valida os dados. As propriedades `decada` e `faixa_popularidade` calculam informações derivadas.
2. **Usuario** representa uma busca, sem nome ou cadastro. O método `ativos()` ignora o que ficou em branco. Já `atende(filme, criterio)` faz uma comparação por vez, reutilizada na filtragem e na soma. Uma nota mínima igual a zero é válida.
3. **Catalogo** lê o CSV como texto, converte os campos e cria um objeto por linha. A coleção interna `_filmes` fica acessível por uma propriedade que devolve uma tupla. O método `buscar` aceita parte do título sem distinguir acentos nos títulos em português. Já `filtrar` usa `all` para exigir que todas as condições obrigatórias sejam verdadeiras.
4. **Recomendador** recebe um catálogo no construtor. O método `recomendar` pede os candidatos filtrados, classifica e corta a lista no limite solicitado. A interface chama `calcular` e `explicar` para preencher os cartões. `surpreender` devolve um filme ou `None`.
5. **A tela** cria um novo perfil com as escolhas atuais. Como o Streamlit reexecuta o programa a cada interação, `st.session_state` registra a busca confirmada e o último sorteio. Se o perfil mudar, a tela pede nova confirmação antes de mostrar os resultados.

O encapsulamento mantém as regras junto dos dados que elas usam. O catálogo **tem** filmes e o recomendador **usa** um catálogo. Essas relações são de colaboração e agregação. Não há necessidade de subclasses. As barras em CSS bastam para comparar percentuais, o que evita acrescentar uma biblioteca de gráficos.

### Experimento só com Python

Depois de instalar os pacotes, abra o interpretador do ambiente virtual na pasta do projeto e cole este trecho.

```python
from catalogo import Catalogo
from models import Usuario
from recomendador import Recomendador

catalogo = Catalogo.carregar()
perfil = Usuario(generos=("Comédia",), humor="Rir", duracao=90,
                 idioma="Português", obrigatorios=("duracao",))
motor = Recomendador(catalogo)
for filme in motor.recomendar(perfil):
    print(filme.titulo, motor.calcular(filme, perfil), motor.explicar(filme, perfil))
```

A vírgula em `("Comédia",)` cria uma tupla de um único item. Experimente retirar o idioma e comparar a primeira posição.

## 4. Algoritmo passo a passo

Primeiro o programa exclui quem falha em uma condição obrigatória. Marcar um campo como obrigatório mantém o peso dele no cálculo dos filmes que passam pelos filtros. Cada critério preenchido rende o peso inteiro ou zero.

| Preferência | Peso | Regra para ganhar pontos |
|---|---:|---|
| Gêneros | 40 | Pelo menos um gênero em comum. |
| Estado de espírito | 20 | O humor escolhido está entre os rótulos do título. |
| Duração | 15 | O filme dura no máximo o valor informado. |
| Década | 10 | O ano pertence à década escolhida, inclusive o primeiro e o último ano. |
| Avaliação | 10 | A nota original do CSV é maior ou igual ao mínimo. |
| Idioma | 5 | O idioma original coincide com o escolhido. |

**Compatibilidade (%) = 100 × soma dos pesos atendidos ÷ soma dos pesos preenchidos.**

A fórmula mede aderência às escolhas. Uma compatibilidade de 100% indica que o título atende a todos os campos com peso selecionados. A experiência de assistir continua subjetiva.

### Conta resolvida

1. No exemplo da demonstração, são possíveis **40 + 20 + 15 + 5 = 80 pontos**. Década e nota estão em branco e saem do denominador.
2. **Minha Mãe É uma Peça** tem o gênero Comédia, o rótulo Rir, 85 minutos e idioma português. Ganha 80 pontos. O cálculo é **100 × 80 ÷ 80 = 100%**.
3. **Tempos Modernos** tem Comédia, Rir e 87 minutos. O idioma indicado na fonte é inglês. Soma **40 + 20 + 15 = 75**. A compatibilidade é **100 × 75 ÷ 80 = 93,75%**.
4. **O Auto da Compadecida** dura 104 minutos. Com o tempo obrigatório, sai antes da pontuação. Se a duração for apenas desejável, soma **40 + 20 + 5 = 65**, ou **81,25%**.
5. Se retirar também a preferência por idioma, os dois primeiros podem obter 75 de 75. O desempate pela nota favorece **Tempos Modernos**, com 8,293 ante 7,714.

### Casos especiais e empates

- Os seis pesos somam 100. A popularidade atua como primeiro desempate ou filtro obrigatório. A faixa **Populares** começa em 5.000 votos, um corte didático que pode ser ajustado em `LIMIAR_VOTOS`. Com menos votos, o título fica em **Menos conhecidos**.
- A ordem é compatibilidade decrescente, faixa preferida, nota decrescente, título e identificador. A ordenação usa os valores completos. A tela arredonda para até duas casas.
- Sem critérios com peso, `calcular` retorna 0 por convenção para evitar divisão por zero. A tela omite a barra e desempata pela faixa, se houver, e pela nota. Sem escolhas, a lista inicial reúne os cinco mais bem avaliados.
- As preferências opcionais afetam a ordem. Um título com zero pontos ainda pode completar a lista caso fiquem poucos candidatos. Com menos de cinco elegíveis, a tela mostra todos. Se nenhum passar, ela orienta a rever as exigências.
- **Surpreenda-me** sorteia com chances iguais entre os cinco primeiros com pontuação positiva. Quando não há critérios com peso, considera todo o conjunto elegível. Em ambos os casos, se houver opções na faixa de popularidade preferida, o sorteio prioriza essas opções. Sem candidatos, não há sorteio.

## 5. Base de dados, fontes e créditos

Os dados factuais vêm do [TMDB Movies Dataset de Asaniczka, no Kaggle](https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies), arquivo **TMDB_movie_dataset_v11.csv**, que reúne metadados do [The Movie Database](https://www.themoviedb.org/). São valores de um recorte estático. O site pode mostrar notas, datas ou números de votos diferentes hoje.

| Coluna local | Procedência ou transformação |
|---|---|
| `id` | Identificador do TMDB. Para conferir um registro, acrescente o ID a `https://www.themoviedb.org/movie/`. |
| `titulo` | Nome de exibição escolhido em português do Brasil ou título usual, associado ao ID. Pode variar por região. |
| `ano`, `duracao` | Ano de `release_date` e duração de `runtime` em minutos. |
| `generos`, `idioma` | Tradução de `genres` e do código `original_language`. O idioma segue a base até para filmes quase sem falas. Não informa dublagem. |
| `nota` | `vote_average` na escala de 0 a 10. É a avaliação do TMDB, independente da afinidade calculada. |
| `popularidade` | Inteiro de `vote_count`. Usamos votos como indicador indireto de alcance. A coluna dinâmica `popularity` do TMDB não entra na conta. |
| `sinopse` | Texto breve redigido para este projeto com base no enredo. |
| `estado_de_espirito` | Curadoria subjetiva. Um filme pode estar associado a mais de uma intenção. |
| `imagem_url` | [Padrão de imagens do TMDB](https://developer.themoviedb.org/docs/image-basics) com tamanho `w342` e o `poster_path` do registro. Pode ficar em branco. |

Exemplos para conferir a identidade dos filmes são [Minha Mãe É uma Peça](https://www.themoviedb.org/movie/203217) e [Tempos Modernos](https://www.themoviedb.org/movie/3082). Para reproduzir as contas, use os valores do CSV entregue.

Os pôsteres pertencem aos respectivos titulares. O CSV guarda URLs e o navegador tenta abrir apenas imagens do domínio `image.tmdb.org`. A [foto da sala de cinema](https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=1600&q=85) vem do Unsplash, sob a [licença do Unsplash](https://unsplash.com/license). A marca tipográfica e a composição dos cartões foram criadas para o projeto. O TMDB não patrocina nem endossa o CineMatch. Para uma publicação pública, confira as condições de uso das fontes e das imagens.

### Como incluir um filme

1. Obtenha o ID e os metadados de uma ficha confiável. Confira se o ID já existe.
2. Acrescente uma linha ao CSV em UTF-8. Use vírgula como delimitador e ponto decimal na nota. Coloque entre aspas duplas os textos com vírgulas. Separe gêneros e humores por `|`, como em `Animação|Comédia`.
3. Escreva a sinopse e escolha os rótulos de humor com o vocabulário existente. Se não tiver uma URL de pôster verificada, deixe o último campo vazio, mantendo a última vírgula.
4. Salve e atualize a página. As opções de gênero, humor, idioma e década são geradas a partir do catálogo. Atualize os testes que conferem a quantidade de registros e a ordem da demonstração se a amostra mudar.

## 6. Testes e reprodução

No Windows, rode `.venv\Scripts\python.exe -m unittest discover -s tests -v`. No macOS ou Linux, use `.venv/bin/python -m unittest discover -s tests -v`. Com o ambiente ativado, serve o mesmo comando nos três sistemas.

```bash
python -m unittest discover -s tests -v
```

Os 17 testes verificam a leitura, falhas de formato, campos inválidos, soma de pesos, critérios abertos, empates, limites, sorteios e o exemplo apresentado. Para verificar a interface manualmente, refaça a demonstração da seção 2, limpe a busca e confira o aviso para duração obrigatória de 10 minutos. Teste ainda a busca sem internet após instalar os pacotes.

## 7. Publicação opcional no Streamlit Community Cloud

1. Crie um repositório no GitHub e envie o **conteúdo** de CineMatch para a raiz, incluindo `.streamlit/config.toml`, `assets/`, `filmes.csv` e `requirements.txt`. Preserve a grafia dos arquivos. Deixe a pasta `.venv` fora do repositório.
2. Entre no [Streamlit Community Cloud](https://share.streamlit.io/) com a conta de quem vai publicar e autorize o acesso ao repositório.
3. Escolha **Create app** e a opção de implantação a partir de um repositório. Selecione o repositório, a ramificação correta e o arquivo principal `app.py`. Se a pasta CineMatch estiver dentro do repositório, aponte para `CineMatch/app.py` e deixe a configuração do Streamlit na raiz.
4. Em **Advanced settings**, selecione Python 3.12. Não há chaves secretas para cadastrar. Clique em **Deploy** e acompanhe o registro da instalação.
5. Teste o link gerado com o perfil da seção 2. Antes de enviar o endereço ao professor, confira as permissões abrindo uma janela privada. Para acesso restrito, conceda acesso ao professor pelas opções de compartilhamento.

Consulte o [guia oficial de implantação](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy). A publicação é opcional e depende de uma conta do responsável. A execução local está disponível sem conta.

## 8. Limitações e próximos experimentos

O recorte é pequeno e inclui muitos títulos em inglês. A média de votos muda com o tempo e o humor é subjetivo. As regras binárias tratam 91 e 150 minutos da mesma maneira diante de um limite opcional de 90. O programa não registra histórico nem verifica em que plataforma um filme está disponível.

Experimentos futuros incluem ampliar o catálogo por idioma, comparar uma penalidade gradual de duração com a regra atual e permitir excluir filmes vistos. Para verificar se uma mudança ajuda, repetir os mesmos perfis nas duas versões e pedir que participantes avaliem a utilidade das listas.
