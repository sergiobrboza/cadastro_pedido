CREATE TABLE cliente(
    codcliente INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nomecliente VARCHAR(150) NOT NULL,
    is_ativo BOOLEAN NOT NULL DEFAULT TRUE);

CREATE TABLE telefone(
    codtelefone INT AUTO_INCREMENT PRIMARY KEY,
    codcliente INT,
    numtelefone VARCHAR(20) NOT NULL,
    FOREIGN KEY(codcliente) references cliente(codcliente));