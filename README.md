# Sistema de Gestão de Peças

## 📌 Descrição

Sistema desenvolvido em Python para automatizar o controle de qualidade de peças em um ambiente industrial.

O sistema realiza validação automática das peças com base em critérios definidos e organiza as peças aprovadas em caixas com capacidade máxima de 10 unidades.

---

## ⚙️ Funcionalidades

- Cadastro de peças
- Validação automática (peso, cor e comprimento)
- Armazenamento em caixas (10 peças por caixa)
- Listagem de peças (aprovadas e reprovadas)
- Remoção de peças
- Geração de relatório final

---

## ▶️ Como executar

1. Instale o Python
2. Abra o terminal na pasta do projeto
3. Execute:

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

## 🧠 Exemplo de uso

### Entrada válida

Peso: 100  
Comprimento: 15  
Cor: azul  

Saída:
Peça APROVADA e armazenada na caixa

---

### Entrada inválida

Peso: 120  
Comprimento: 30  
Cor: vermelho  

Saída:
Peça REPROVADA  
Motivos: Peso fora do padrão, Cor inválida, Comprimento fora do padrão

---

## 🧠 Tecnologias utilizadas

- Python 3
- Estruturas de dados (listas e dicionários)

---

## 🚀 Diferenciais do projeto

- Geração automática de ID
- Tratamento de erros de entrada
- Separação clara entre peças aprovadas e reprovadas
- Organização visual dos dados
- Rastreamento das peças por caixa

---

## 👨‍💻 Autor

Felipe Andrade