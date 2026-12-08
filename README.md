# 🛡️ DIO Agent — Especialização em Análise de Vulnerabilidades (AppSec)

Este repositório evolui o [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
para funcionar como um **mentor de cibersegurança**: em vez de
responder correções prontas, ele analisa o contexto, avalia impacto,
probabilidade e severidade, e só então orienta a correção — do mesmo
jeito que um profissional de segurança faria.

Nenhum modelo foi treinado. Toda a especialização vem de arquivos
Markdown lidos pelo agente: uma **skill**, um **arquivo de
conhecimento** e ajustes na **persona** e no **AGENTS.md**.

---

## 🎯 A especialização dada ao agente (e por quê)

Escolhi especializar o agente em **análise de vulnerabilidades de
AppSec**, com foco inicial em **SQL Injection**, porque é uma das
falhas mais comuns e didáticas para demonstrar o raciocínio completo de
segurança: identificar a falha, avaliar o risco, relacioná-la a um
framework reconhecido (MITRE ATT&CK / OWASP) e propor a correção
validada.

O objetivo não foi criar um agente que "corrige código", mas um agente
que **pergunta antes de agir** — simulando o comportamento real de um
analista de segurança, que nunca aplica mudanças sem entender o
contexto do ambiente.

---

## 📁 Arquivos criados ou alterados

```
.
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md          # roteiro que o agente segue
│       └── README.md         # explicação da skill 
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md    # vulnerabilidade, ameaça, risco, tríade CIA
│   ├── persona.md                # trecho acrescentado ao agent/persona.md
│   └── app.py                    # implementa autenticação segurança
├── AGENTS.md                     # linha acrescentada à tabela de skills do AGENTS.md
├── lab/
│   ├── antes-app.py              # código de laboratório vulnerável (SQL Injection)
│   └── depois-app.py             # código corrigido com consulta parametrizada
└── images/                       # prints da análise do agente
```

> Os arquivos `agent/persona.md` e `AGENTS.md`
> contêm os **trechos** que devem ser colados, respectivamente, dentro
> de `agent/persona.md` e na tabela de skills de `AGENTS.md` do
> repositório original do DIO Agent — mantidos separados aqui apenas
> para deixar claro o que foi efetivamente adicionado/alterado.

- **`skills/vulnerability-analysis/SKILL.md`** — roteiro com regras
  defensivas que o agente segue (perguntar contexto, classificar risco,
  citar MITRE ATT&CK, propor correção, validar);
- **`skills/vulnerability-analysis/README.md`** — explicação da skill
  em linguagem humana;
- **`agent/knowledge/security-basics.md`** — conceitos de
  vulnerabilidade, ameaça, risco e a tríade CIA (confidencialidade,
  integridade, disponibilidade), além da tabela de severidade usada
  pelo agente;
- **`agent/persona.md`** — recebeu o trecho de `agent/persona.md`,
  instruindo o agente a assumir a postura de mentor de segurança;
- **`AGENTS.md`** — recebeu a linha de `AGENTS.md` na
  tabela de skills, para o agente saber quando acionar
  `vulnerability-analysis`.

---

## ⚙️ Como rodar o agente (harness)

1. Clone o repositório base do DIO Agent:
   ```
   git clone https://github.com/digitalinnovationone/dio-agent
   ```
2. Copie os arquivos deste repositório (`skills/vulnerability-analysis/`,
   `agent/knowledge/security-basics.md`) para dentro da pasta clonada,
   e aplique os trechos de `agent/persona.md` e
   `AGENTS.md` nos respectivos arquivos originais;
3. Instale o Hermes conforme a documentação do README do DIO Agent;
4. **Importante**: abra o terminal **dentro da pasta do projeto** antes
   de rodar `hermes` — se for aberto em outro diretório, o agente não
   encontra os arquivos de skill/conhecimento;
5. Rode o `hermes` e inicie uma conversa com o agente.

---

## 🧪 Teste realizado

1. Criei `lab/antes-app.py`, um app de login de laboratório com SQL
   Injection proposital (consulta montada por concatenação de string);
2. Pedi ao agente, como especialista em AppSec, que analisasse o
   arquivo;
3. O agente perguntou o contexto (ambiente de laboratório, sem dados
   reais) antes de prosseguir — ver print em `images/`;
4. O agente identificou a falha, classificou impacto/probabilidade/
   severidade, citou a técnica do MITRE ATT&CK correspondente e
   reescreveu a consulta como parametrizada;
5. Apliquei a correção em `lab/depois-app.py` e pedi uma nova análise
   ao agente, que confirmou a mitigação do SQL Injection.

> ✍️ _As capturas de tela disponíveis na pasta images/ documentam a interação com o DIO Agent durante o processo de análise de vulnerabilidades. \
> Os registros demonstram a utilização da skill vulnerability-analysis, incluindo a análise do código-fonte, a identificação de possíveis falhas de segurança, a avaliação dos riscos e as orientações para correção. \
>As evidências foram organizadas para demonstrar o funcionamento do agente como um mentor de segurança, priorizando a compreensão do contexto e a apresentação de recomendações fundamentadas.._

---

## 💡 Melhoria escolhida para evoluir o agente

> ✍️ _A melhoria escolhida foi a padronização do formato de saída das análises de vulnerabilidades. A proposta consiste em estabelecer uma estrutura padronizada para os relatórios gerados pelo DIO Agent, permitindo que as informações sejam apresentadas de maneira organizada, objetiva e consistente._

---

## ⚠️ Nota ética

Todos os testes foram feitos **exclusivamente** com código e
servidores próprios, em ambiente de laboratório isolado, sem qualquer
dado real ou de terceiros envolvido. O objetivo deste projeto é
formação em segurança defensiva, nunca a criação ou uso de técnicas
ofensivas reais.

## 👤 Autor

Nome: Bianca Barros \
Curso: GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades \
Data: 08/12/2026
