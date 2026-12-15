# CineMatch — Sistema Inteligente de Recomendação de Filmes

## Plano inicial e arquitetura

**Problema.** Quem tem 90 minutos livres e quer rir costuma gastar parte desse tempo procurando um filme. As notas medem a opinião do público, mas dizem pouco sobre o que cabe nessa sessão. A proposta é transformar a intenção do momento em uma lista curta, explicando cada escolha.

**Objetivos de aprendizagem.** Modelar o domínio com objetos, importar e validar dados com Pandas, construir uma interface em Streamlit e justificar uma decisão com pesos. Aprender a testar os limites de cada regra e comunicar o resultado para quem não programa.

**Resultado esperado.** Uma aplicação local com 100 filmes reais e até cinco sugestões por consulta. O usuário poderá transformar uma preferência em exigência, conferir por que um título entrou na lista e pedir um sorteio. O cálculo deve funcionar sem internet.

## Organização e ferramentas

A interface em Python coleta as escolhas. O Pandas lê o CSV e o catálogo converte as linhas em objetos. As regras de seleção ficam separadas da tela, o que permite testar o programa pelo terminal. O Git pode registrar as etapas e o GitHub pode hospedar o código e desenhar o diagrama Mermaid abaixo.

```mermaid
classDiagram
    direction TB
    class Recomendador {
        -Catalogo _catalogo
        +dict PESOS
        +calcular(filme, usuario) float
        +recomendar(usuario, limite) list
        +surpreender(usuario) Filme
        +explicar(filme, usuario) str
    }
    class Catalogo {
        -tuple _filmes
        +filmes tuple
        +carregar(caminho) Catalogo
        +buscar(trecho) list
        +filtrar(usuario) list
    }
    class Usuario {
        +tuple generos
        +str humor
        +int duracao
        +int decada
        +float nota
        +str idioma
        +str popularidade
        +tuple obrigatorios
        +ativos() tuple
        +atende(filme, criterio) bool
    }
    class Filme {
        +int id
        +str titulo
        +int ano
        +tuple generos
        +int duracao
        +float nota
        +str idioma
        +str sinopse
        +tuple estado_de_espirito
        +int popularidade
        +str imagem_url
        +decada int
        +faixa_popularidade str
        +tem_genero(generos) bool
    }
    Recomendador --> "1" Catalogo : consulta
    Recomendador ..> Usuario : recebe
    Catalogo "1" o-- "0..*" Filme : reúne
    Catalogo ..> Usuario : aplica exigências
    Usuario ..> Filme : compara
```

O sinal `+` indica acesso público e `-` identifica um detalhe interno. A linha com losango indica que o catálogo reúne filmes. As setas pontilhadas mostram uso temporário. O sorteio pode devolver `None` quando não houver candidato.

## Metodologia e cronograma de quatro semanas

| Semana | Atividades | Como verificar a entrega |
|---|---|---|
| 1 | Validar o problema e o desenho das classes. Conferir a fonte e montar uma amostra. | Ler dez filmes e localizar um deles pelo título. |
| 2 | Implementar a pontuação, os filtros e o sorteio. Completar o CSV e escrever sinopses. | Comparar o resultado com uma conta à mão e testar uma busca vazia. |
| 3 | Ligar os objetos à tela. Revisar a navegação no celular e sem conexão. | Repetir um perfil de teste em duas larguras de tela e conferir o pôster alternativo. |
| 4 | Congelar as funcionalidades, revisar documentação e ensaiar. | Instalar do zero, executar os testes e fazer duas apresentações cronometradas. |

A versão mínima termina na segunda semana com o cálculo funcionando pelo terminal. Reservar o fim de cada semana para dúvidas e provas, antecipando a integração se uma avaliação coincidir com a entrega. Registrar uma evidência por etapa, como um teste, uma captura ou um commit, para apoiar os formulários da disciplina.

**Divisão sugerida para três pessoas.** A primeira cuida da origem dos dados, de Filme e do catálogo. A segunda implementa Usuario, o cálculo e os testes. A terceira desenvolve a tela e coordena documentação e ensaio. Cada pessoa revisa uma parte de outra e pratica a explicação do cálculo. Em trabalho individual, seguir a mesma ordem por semana.

**Apresentação.** Começar com uma noite de pouco tempo livre. Mostrar uma comédia que caiba em 90 minutos, comparar a nota do público com a compatibilidade e demonstrar o sorteio. Encerrar com uma decisão de projeto e uma melhoria. Reservar dez segundos para imprevistos e manter um exemplo pronto para o caso de falha de rede.
