# Sistema de Gestão de Peças

## 📌 Descrição

Sistema desenvolvido em Python para automatizar o controle de qualidade de peças em um ambiente industrial.

O sistema realiza validação automática das peças com base em critérios definidos e organiza as peças aprovadas em caixas com capacidade máxima de 10 unidades.

Como diferencial, o sistema também gera automaticamente um arquivo Excel para cada caixa fechada, contendo os dados das peças aprovadas.

---

## ⚙️ Funcionalidades

- Cadastro de peças
- Validação automática (peso, cor e comprimento)
- Armazenamento em caixas (10 peças por caixa)
- Geração automática de arquivos Excel para cada caixa fechada
- Listagem de peças (aprovadas e reprovadas)
- Remoção de peças
- Geração de relatório final (exibido no terminal)

---

## ▶️ Como executar

1. Instale o Python
2. Instale a biblioteca necessária:

pip install openpyxl

3. Execute o sistema:

python main.py

---

## 🧪 Demonstração do sistema

### Cadastro de peça aprovada

![Peça Aprovada](prints/aprovada.png)

---

### Cadastro de peça reprovada

![Peça Reprovada](prints/reprovada.png)

---

### Listagem de peças

![Listagem](prints/listagem.png)

---

### Caixa fechada automaticamente

![Caixa](prints/caixa.png)

---

### Relatório final

![Relatório](prints/relatorio.png)

---

### Arquivo Excel gerado ao fechar a caixa

![Excel](prints/excel.png)

---

## 🧠 Exemplo de uso

### Entrada válida

Peso: 100  
Cor: azul  
Comprimento: 15  

Saída:  
Peça APROVADA e armazenada na caixa

---

### Entrada inválida

Peso: 120  
Cor: vermelho  
Comprimento: 30  

Saída:  
Peça REPROVADA  
Motivos: Peso fora do padrão, Cor inválida, Comprimento fora do padrão

---

## 📊 Estrutura do Excel gerado

Cada arquivo Excel representa uma caixa e contém:

- Colunas: ID, Peso, Cor, Comprimento  
- Linhas: até 10 peças aprovadas  
- Apenas peças aprovadas são exportadas  

---

## 🧠 Tecnologias utilizadas

- Python 3
- OpenPyXL (geração de arquivos Excel)
- Estruturas de dados (listas e dicionários)

---

## 🚀 Diferenciais do projeto

- Geração automática de ID
- Tratamento de erros de entrada
- Separação clara entre peças aprovadas e reprovadas
- Organização visual dos dados
- Rastreamento das peças por caixa
- Geração automática de arquivos Excel para cada caixa fechada

---

## 👨‍💻 Autor

Felipe Andrade