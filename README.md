# Sistema de Cadastro de Clientes (Python + PySide6 + MVC)

Aplicação desktop desenvolvida em Python utilizando PySide6 para a interface gráfica e MySQL para persistência dos dados. O projeto segue o padrão arquitetural MVC (Model-View-Controller), garantindo melhor organização e manutenção do código.

## Funcionalidades

* Cadastro de clientes
* Edição e exclusão de clientes
* Busca de clientes por nome
* Exibição em tabela interativa
* Integração com banco de dados MySQL

## Arquitetura

* **Model:** Responsável pela comunicação com o banco de dados (CRUD)
* **View:** Interface gráfica desenvolvida com PySide6
* **Controller:** Realiza a ligação entre Model e View, controlando o fluxo da aplicação

## Tecnologias Utilizadas

* Python
* PySide6 (Qt for Python)
* MySQL / MySQL Connector
* Padrão MVC

## Estrutura do Projeto

```
src/
├── controller/
│   ├── app_controller.py
│   └── cliente_controller.py
├── model/
│   ├── acess_cliente.py
│   ├── database_connection.py
│   └── database.sql
├── views/
│   ├── cliente_view.py
│   └── inicial_view.py
└── run.py
```

## Como Executar

1. Instale as dependências:

```
pip install -r requirements.txt
```

2. Configure o banco de dados executando o arquivo `database.sql` no MySQL.

3. Execute a aplicação:

```
python run.py
```

## Próximos Passos (Em Desenvolvimento)

A próxima etapa será implementar o **módulo de pedidos**, onde:

* Cada cliente poderá ter um ou mais pedidos associados
* Funcionalidades de cadastro, edição e consulta de pedidos serão adicionadas
* Tabelas serão relacionadas no banco de dados

---

Caso tenha sugestões ou queira contribuir, fique à vontade para abrir uma issue ou enviar um pull request! 🚀


