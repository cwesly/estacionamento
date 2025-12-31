# 🚗 Sistema de Gerenciamento de Estacionamento

Projeto desenvolvido como **Trabalho Final** da disciplina de Programação Web do curso de Análise e Desenvolvimento de Sistemas (IFPI).

O sistema gerencia o fluxo de entrada e saída de veículos, realiza o cálculo automático de cobrança e possui um sistema de autenticação manual.

## 📋 Requisitos do Projeto

O projeto atende aos seguintes requisitos obrigatórios:

- [x] **Login e Autenticação**: Sistema próprio de login com validação de sessão manual.
- [x] **Cadastro de Usuários**: Interface para criação de novas contas de acesso.
- [x] **DER (Diagrama Entidade-Relacionamento)**: Estrutura de banco de dados relacional.
- [x] **CRUD Completo**: Cadastro de veículos e movimentações.

## 🛠️ Tecnologias Utilizadas

* **Python 3.12**
* **Django 5.0** (Framework Web)
* **SQLite** (Banco de Dados)
* **Bootstrap 5** (Estilização e Responsividade)
* **Hashlib** (Criptografia SHA256 para senhas)

## ⚙️ Funcionalidades Principais

1.  **Autenticação Manual**: Controle de acesso sem utilizar as views genéricas do Django, manipulando sessões e hashes de senha diretamente.
2.  **Controle de Pátio**: Visualização em tempo real dos veículos estacionados.
3.  **Entrada Inteligente**: Validação para impedir que um veículo já estacionado registre nova entrada.
4.  **Saída e Cobrança**:
    * Cálculo automático do valor baseado no tempo de permanência.
    * Opção de definir o valor da hora manualmente no momento da saída (Padrão: R$ 5,00/h).
    * Confirmação de dados antes de efetivar o pagamento.
5.  **Histórico Financeiro**: Relatório de todos os veículos que já saíram e valores arrecadados.
6.  **Padronização**: Conversão automática de placas para letras maiúsculas.

## 🗂️ Diagrama do Banco de Dados (DER)

As principais entidades do sistema são `Usuario`, `Veiculo` e `Movimento`.

<img width="468" height="376" alt="Diagrama Estacionamento" src="https://github.com/user-attachments/assets/6fe0431c-1787-4bce-bf0d-2ac38e896acd" />


> *O diagrama mostra a relação onde um Veículo pode ter várias Movimentações (1:N).*

## 🚀 Como rodar o projeto localmente

### 1. Clone o repositório

```bash
git clone [https://github.com/SEU-USUARIO/estacionamento-django.git](https://github.com/SEU-USUARIO/estacionamento-django.git)
cd estacionamento-django
```

### 2. Crie e ative um ambiente virtual

```bash
python -m venv venv

# No Windows:
.\venv\Scripts\activate

# No Linux/Mac:
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Realize as migrações

```bash
python manage.py migrate
```

### 5. Execute o servidor

```bash
python manage.py runserver
```

### 6. Acesse no navegador

Acesse o link: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
