CREATE DATABASE GAMES;
USE GAMES;


CREATE TABLE `consoles` (
  `id` int PRIMARY KEY AUTO_INCREMENT,
  `nomeConsole` VARCHAR(255) UNIQUE NOT NULL,
  `fabricante` varchar(255) NOT NULL,
  `anoLancamento` int NOT NULL
);

CREATE TABLE `jogos` (
  `id` int PRIMARY KEY AUTO_INCREMENT,
  `nomeJogo` varchar(255) UNIQUE NOT NULL,
  `anoLancamento` int NOT NULL,
  `consoleId` int NOT NULL
);

ALTER TABLE `jogos` ADD FOREIGN KEY (`consoleId`) REFERENCES `consoles` (`id`);

INSERT INTO consoles(nomeConsole, fabricante, anoLancamento) values 
("NeoGeo", "SNK", 1990), ("Atari 2600", "Atari", 1977);

select * from consoles