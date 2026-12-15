# CineMatch | Roteiro e guia de estudo

## Apresentação presencial em até dois minutos

A fala sugerida ocupa cerca de 1 min 50 s, com dez segundos de reserva. Antes de começar, deixe a tela aberta com Rir, Comédia, 90 minutos e Português preenchidos. Marque a duração como obrigatória. Ensaie com cronômetro e adapte a fala à sua experiência.

### 0:00 a 0:18 | O problema

“Você já gastou mais tempo escolhendo um filme do que assistindo? Imagine que hoje você só tem uma hora e meia livre e quer rir. O CineMatch compara suas preferências com cem filmes e sugere até cinco opções.”

### 0:18 a 0:48 | A demonstração

“Escolhi comédia, marquei que quero rir e dei preferência a filmes em português. Como preciso terminar em noventa minutos, marquei esse limite como obrigatório. Vou pedir as recomendações. Minha Mãe É uma Peça aparece em primeiro. Dura oitenta e cinco minutos e combina com tudo o que eu pedi.”

### 0:48 a 1:19 | A conta

“A estrela mostra a nota do público. Já a barra compara o filme com a minha busca. Tempos Modernos tem uma nota maior, mas fica em segundo. Ele ganha quarenta pontos pelo gênero, vinte pelo humor e quinze pelo tempo. Perde cinco pelo idioma. São setenta e cinco pontos de oitenta, ou noventa e três vírgula setenta e cinco por cento.”

### 1:19 a 1:50 | O que aprendi

“Usei quatro classes para dividir o trabalho. Filme guarda a ficha, Usuario registra as escolhas, Catalogo aplica os filtros e Recomendador organiza a lista. Aprendi a ler dados e testar as regras separadamente da tela. Se eu ainda estiver em dúvida, Surpreenda-me sorteia uma opção. Um próximo passo seria lembrar os filmes que já assisti.”

## Sugestão visual em quatro slides

| Slide | O que o público vê | Ação de quem apresenta |
|---|---|---|
| 1 | CineMatch e uma sala de cinema. | Pergunte o que assistir em 90 minutos. |
| 2 | Minha Mãe É uma Peça, 85 minutos e 100%. | Clique em Recomendar filmes e mostre o primeiro cartão. |
| 3 | Tempos Modernos e o cálculo de 75 em 80. | Compare a nota do público e a compatibilidade. |
| 4 | As quatro classes e o papel de cada uma. | Demonstre o sorteio, se houver tempo, e encerre com a melhoria proposta. |

Se houver pouco tempo, use os slides como apoio e pule o sorteio. Se a rede falhar, a aplicação local continua calculando as recomendações com a imagem alternativa.

## 21 perguntas para a defesa

### Organização do programa

**1. Por que usar orientação a objetos?**

Cada objeto reúne dados e operações de uma parte do problema. Posso mudar o cálculo em Recomendador e repetir os testes sem abrir a interface.

**2. O que a classe Filme faz além de guardar dados?**

Valida a ficha, calcula a década e a faixa de popularidade e verifica se há algum gênero em comum. Por exemplo, um lançamento de 2009 pertence à década de 2000.

**3. O que representa Usuario se não há login?**

Representa uma busca. Guarda as escolhas e a lista de exigências. Duas pessoas podem testar preferências distintas no mesmo computador sem criar contas.

**4. Por que separar Catalogo de Recomendador?**

O catálogo conhece a coleção e elimina as opções proibidas pelos filtros. O recomendador recebe os títulos elegíveis e decide a ordem. A mesma coleção pode servir a vários perfis.

**5. Onde aparece o encapsulamento?**

Catalogo mantém `_filmes` como atributo interno e expõe uma tupla por uma propriedade. Isso evita que outro trecho altere a coleção com append. O sublinhado indica uso interno por convenção em Python.

**6. Onde está o construtor das classes de dados?**

O decorador dataclass gera o método `__init__` com os campos declarados. Logo depois, `__post_init__` valida os valores. Já Catalogo e Recomendador têm construtores escritos explicitamente.

**7. Por que não criar uma classe para cada gênero?**

Um título pode ser comédia e drama ao mesmo tempo. Uma coleção de gêneros representa isso de forma direta. Criar subclasses só para esses rótulos complicaria a modelagem.

### Pontuação e filtros

**8. Como o programa escolhe os cinco filmes?**

Aplica as exigências, calcula a compatibilidade de cada filme restante, ordena a lista e devolve os cinco primeiros. Se restarem dois filmes, mostra apenas esses dois.

**9. Como os pesos influenciam a ordem?**

Com todos os critérios ativos, gênero vale 40 e idioma vale 5. Se dois filmes só diferirem nesses critérios, atender ao gênero rende 35 pontos a mais que atender apenas ao idioma.

**10. Por que o denominador pode ser 80?**

No exemplo, gênero, humor, duração e idioma valem 40, 20, 15 e 5. Os campos em aberto saem da conta. Dividir por 100 nesse caso impediria até uma combinação perfeita de atingir 100%.

**11. O que distingue um filtro obrigatório de uma preferência?**

Um título de 104 minutos some da busca se o limite obrigatório for 90. Se o tempo for opcional, continua elegível e perde os 15 pontos de duração. O limite inclui exatamente 90 minutos.

**12. O que acontece se eu não preencher nada?**

Não há pesos para dividir. O método retorna zero por convenção, todos empatam e a tela exibe as melhores notas sem barra de afinidade. O sorteio pode escolher qualquer título.

**13. Qual a diferença entre nota e compatibilidade?**

A nota é a média do público na base do TMDB. A compatibilidade depende da busca. Um filme com nota 7,714 pode combinar 100% com uma pessoa e ficar em outra posição para outra.

**14. Como funcionam a popularidade e o sorteio?**

A partir de 5.000 votos, o filme entra na faixa popular. A faixa desempata ou vira exigência. No sorteio com pesos, concorrem os cinco primeiros com pontos positivos, priorizando a faixa pedida se houver opção nela.

### Dados, testes e melhorias

**15. Por que escolher Pandas?**

A função read_csv interpreta a tabela, inclusive textos entre aspas que contêm vírgulas. Depois conferimos os nomes das colunas e convertemos as linhas em objetos Filme.

**16. Por que escolher Streamlit?**

É possível ligar controles e botões a funções Python com pouco código. Como o programa roda novamente a cada interação, usamos o estado da sessão para preservar a busca e o filme sorteado.

**17. O sistema aprende como uma inteligência artificial?**

Esta versão segue regras definidas no código. Um modelo de aprendizado de máquina poderia estimar preferências a partir de avaliações anteriores. Aqui não há treinamento nem histórico.

**18. Como adicionar um filme com segurança?**

Confira um ID único no TMDB, copie os dados factuais e escreva uma sinopse própria. Separe os gêneros com a barra vertical, mantenha o UTF-8, revise os testes da amostra e execute a suíte novamente.

**19. Como provar que o cálculo está certo?**

Faça a soma à mão para Tempos Modernos. O teste compara os 93,75% esperados com o valor calculado. Outros testes variam um critério de cada vez e verificam limites e empates.

**20. Quais são as limitações da base?**

Cem títulos representam uma seleção pequena. Notas e votos mudam, e o humor é uma interpretação. Em filmes quase sem falas, o idioma cadastrado pode descrever mal a experiência de assistir.

**21. O que você melhoraria e como avaliaria o resultado?**

Permitiria ocultar os filmes já vistos. Compararia buscas iguais com e sem esse filtro e perguntaria se a pessoa encontrou algo novo que gostaria de assistir.

## Reflexão para o formulário da disciplina

Use um caso observado no seu ensaio. Registre o que esperava, o que aconteceu, qual trecho do programa explica o resultado e o que mudaria. Uma boa experiência é retirar a preferência por idioma e observar o desempate pela nota. Relate o que você mesmo testou e as dúvidas que ainda tiver.
