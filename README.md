🧩 Sistema de Cadastro de Usuários (CRUD + Tkinter)

Este projeto é um sistema completo de cadastro de usuários, desenvolvido em Python, utilizando:

Tkinter (Interface gráfica)

SQLite (Banco de dados local)

SHA256 para criptografia de senhas

CRUD completo (Create, Read, Update, Delete)

🖼 O objetivo é demonstrar um sistema simples, funcional e organizado para gerenciamento de usuários, podendo ser usado para estudos, projetos pessoais ou como base para aplicações maiores.

🚀 Funcionalidades

✔ Cadastrar usuário

✔ Atualizar dados

✔ Excluir usuário

✔ Listar usuários

✔ Seleção automática na tabela

✔ Interface gráfica com Tkinter

✔ Criptografia de senhas

✔ Versão alternativa via terminal (CLI)

🖼 Interface Gráfica

A interface gráfica foi construída com Tkinter, contendo:

-Campos de entrada (Nome, E-mail, Senha)

-Tabela interativa (Treeview)

-Botões de ação

-Mensagens de confirmação/erro

-Preenchimento automático ao selecionar um usuário

🖥️ Como rodar o projeto
1. Instale o Python 3.8+
   
Baixe em https://python.org


3. Clone o repositório

git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO

4. Instale dependências:

pip install -r requirements.txt

5. Rodando a interface gráfica:

python app.py

6. Rodando o menu do terminal:
python menu.py


🛡️ Segurança

As senhas são criptografadas utilizando:

hashlib.sha256()
