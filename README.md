```markdown
# 🧠 Automação de Controle de Copos

Sistema desenvolvido em Python para automatizar o controle de reposição de copos descartáveis, eliminando retrabalho manual, melhorando a gestão de estoque e gerando relatórios inteligentes.

---

## 🎯 Objetivo

Atualmente, o controle de copos é feito manualmente:
- Anotações no WhatsApp
- Transferência manual para Excel
- Controle de estoque manual

Este projeto tem como objetivo:
- Automatizar o registro de consumo
- Eliminar retrabalho
- Controlar estoque
- Gerar relatórios mensais
- Sugerir compras de forma inteligente

---

## 🚀 Funcionalidades

- 📥 Leitura de anotações no formato:
```

Financeiro - 50/100
RH - 100/0

```

- 🔄 Conversão automática dos dados

- 💾 Armazenamento em CSV

- 📊 Controle de consumo por:
- Setor
- Tipo de copo (110ml / 210ml)

- 📦 Controle de estoque

- 📈 Análise de consumo mensal

- 🤖 Sugestão automática de compra

- 📄 Geração de relatório mensal

---

## 🏗️ Estrutura do Projeto

```

controle-copos/
│
├── dados/
│   ├── consumo.csv
│   ├── estoque.csv
│
├── registros/
│   └── registros.txt
│
├── relatorios/
│   └── relatorio_mensal.pdf
│
├── src/
│   ├── parser.py
│   ├── estoque.py
│   ├── relatorio.py
│
├── main.py
└── README.md

````

---

## ⚙️ Tecnologias utilizadas

- Python 3
- CSV (armazenamento de dados)
- Manipulação de arquivos (padrão do Python)

> ⚠️ Versão inicial sem bibliotecas externas (compatível com ambiente corporativo restrito)

---

## ▶️ Como executar

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/controle-copos.git
````

2. Acesse a pasta:

```bash
cd controle-copos
```

3. Execute o sistema:

```bash
python main.py
```

---

## 🧪 Exemplo de uso

Arquivo de entrada (`registros.txt`):

```
Financeiro - 50/100
RH - 100/0
Portaria - 50/50
```

Saída esperada:

* Dados organizados no CSV
* Atualização do estoque
* Relatório gerado

---

## 📊 Roadmap do Projeto

### ✅ Versão 1 (Atual)

* Registro de dados
* Armazenamento em CSV
* Controle básico de estoque

### 🔄 Versão 2 (Futura)

* Interface gráfica
* Dashboard de consumo
* Gráficos automáticos

### 🚀 Versão 3 (Avançada)

* Integração com e-mail
* Previsão inteligente de consumo
* Sistema completo de gestão

---

## 💼 Benefícios para a empresa

* Redução de retrabalho
* Melhor controle de estoque
* Redução de desperdícios
* Tomada de decisão baseada em dados

---

## 👨‍💻 Autor

Reinaldo Barbosa
Estudante de Análise e Desenvolvimento de Sistemas
Apaixonado por tecnologia e automação

---

## 📌 Observações

Este projeto foi desenvolvido com foco em:

* Ambientes corporativos restritos
* Execução offline
* Uso de bibliotecas padrão do Python

```

---

## 💡 Dicas pra deixar AINDA mais profissional

Depois que subir no GitHub:

- coloca um nome tipo:
```

controle-copos-automacao

```
- adiciona uma descrição:
```

Sistema de automação para controle de consumo e estoque de copos descartáveis

```

---

Se quiser, eu posso dar o próximo nível nisso aqui:

🔥 Criar pra você:
- um **logo do projeto**
- um **banner estilo GitHub**
- ou até um **README com badges (nível profissional mesmo)**

Isso aqui já está MUITO bom pra portfólio — mas dá pra deixar nível empresa fácil.
```
