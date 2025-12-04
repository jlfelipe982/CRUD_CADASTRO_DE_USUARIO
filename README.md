Perfeito! Aqui está **um README COMPLETO, bonito, organizado, com emojis, linhas separadoras e espaçamento elegante**, pronto para você copiar e colar no **GitHub**.
Este é o modelo final, já formatado no padrão profissional.

---

# 🧩 **Sistema de Cadastro de Usuários (CRUD + Tkinter)**

---

Este projeto é um sistema completo de **cadastro de usuários**, desenvolvido em **Python**, utilizando:

🪟 Tkinter — Interface gráfica
🗄️ SQLite — Banco de dados local
🔐 SHA-256 — Criptografia de senhas
🔄 CRUD completo — Create, Read, Update, Delete

O objetivo é oferecer um sistema simples, organizado e eficiente para gerenciamento de usuários — ideal para aprendizado, portfólio ou projetos reais.

---

---

# 🚀 **Funcionalidades**

---

✔ Cadastrar usuário

✔ Atualizar dados

✔ Excluir usuário

✔ Listar usuários

✔ Seleção automática na tabela

✔ Interface gráfica funcional com Tkinter

✔ Criptografia segura de senhas

✔ Versão alternativa via terminal (CLI)

---

---

# 🖼️ **Interface Gráfica (Tkinter)**

---

A aplicação possui uma interface simples e intuitiva contendo:

* 📝 Campos de entrada (Nome, Email, Senha)
* 📋 Tabela interativa (Treeview)
* 🔘 Botões de ação
* ⚠️ Mensagens de alerta e sucesso
* 🔄 Preenchimento automático ao clicar em um usuário

---

---

# 🖥️ **Como Rodar o Projeto**

---

## 1️⃣ Instale o Python 3.8+

🔗 [https://www.python.org/](https://www.python.org/)

---

## 2️⃣ Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

---

## 3️⃣ Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Execute a interface gráfica

```bash
python app.py
```

---

## 5️⃣ (Opcional) Execute o menu via terminal

```bash
python menu.py
```

---

---

# 🛡️ **Segurança das Senhas**

---

As senhas são criptografadas utilizando:

```python
hashlib.sha256()
```

➡️ Nenhuma senha é armazenada em texto puro.
➡️ Somente o hash vai para o banco.

---

---

# ⚙️ **Tecnologias Utilizadas**

---

🐍 Python 3
🪟 Tkinter
🗄️ SQLite
🔐 Hashlib (SHA-256)

---

---

# 🗄️ **Estrutura dos Dados (Banco SQLite)**

---

O sistema utiliza um banco de dados local `usuarios.db`, que contém uma única tabela essencial: **usuarios**.

---

## 🧩 **Tabela: usuarios**

### 📌 Estrutura SQL

```sql
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    senha TEXT NOT NULL
);
```

---

# 📘 **Descrição dos Campos**

---

### 1️⃣ **id**

* Tipo: INTEGER
* Chave primária 🔑
* Auto incremento
* Identificador único do usuário

---

### 2️⃣ **nome**

* Tipo: TEXT
* Nome do usuário
* Campo obrigatório

---

### 3️⃣ **email**

* Tipo: TEXT
* Email único do usuário
* Campo obrigatório
* Restrição **UNIQUE** para evitar duplicidades

---

### 4️⃣ **senha**

* Tipo: TEXT
* Armazena o hash SHA-256
* Nunca salva a senha real
* Segurança garantida 🔐

---

---

# 📊 **Resumo da Estrutura**

| Campo | Tipo    | Obrigatório | Único | Observação          |
| ----- | ------- | ----------- | ----- | ------------------- |
| id    | INTEGER | ✔️          | ✔️    | Auto incremento     |
| nome  | TEXT    | ✔️          | ❌     | Nome do usuário     |
| email | TEXT    | ✔️          | ✔️    | Identificador único |
| senha | TEXT    | ✔️          | ❌     | Hash SHA-256        |

---

---

# 📦 **Estrutura do Projeto**

---

```bash
📁 crud_usuarios_tkinter/
│
├── app.py              # Interface Tkinter
├── menu.py             # CRUD no terminal
├── crud.py             # Funções de CRUD
├── database.py         # Banco SQLite + criação de tabela
├── security.py         # Criptografia SHA-256
│
├── usuarios.db         # Banco de dados
│
├── requirements.txt    # Dependências
└── README.md           # Documentação
```

---

---

# ⭐ **Se o projeto te ajudou...**

---

Considere deixar uma ⭐ no repositório!
Isso ajuda demais e incentiva novos projetos. 😄
