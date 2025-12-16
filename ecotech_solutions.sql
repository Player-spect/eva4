-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Dec 16, 2025 at 03:05 PM
-- Server version: 9.1.0
-- PHP Version: 8.3.14

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `ecotech_solutions`
--
CREATE DATABASE IF NOT EXISTS `ecotech_solutions` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE `ecotech_solutions`;

-- --------------------------------------------------------

--
-- Table structure for table `asignaciones_proyectos`
--

DROP TABLE IF EXISTS `asignaciones_proyectos`;
CREATE TABLE IF NOT EXISTS `asignaciones_proyectos` (
  `empleado_id` int NOT NULL,
  `proyecto_id` int NOT NULL,
  PRIMARY KEY (`empleado_id`,`proyecto_id`),
  KEY `proyecto_id` (`proyecto_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `departamentos`
--

DROP TABLE IF EXISTS `departamentos`;
CREATE TABLE IF NOT EXISTS `departamentos` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) DEFAULT NULL,
  `gerente_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `gerente_id` (`gerente_id`)
) ENGINE=MyISAM AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `departamentos`
--

INSERT INTO `departamentos` (`id`, `nombre`, `gerente_id`) VALUES
(14, 'asdasd', 10),
(10, '1234', 10),
(13, 'Flpjera', 10);

-- --------------------------------------------------------

--
-- Table structure for table `empleados`
--

DROP TABLE IF EXISTS `empleados`;
CREATE TABLE IF NOT EXISTS `empleados` (
  `id` int NOT NULL,
  `fecha_contrato` date DEFAULT NULL,
  `salario` decimal(10,2) DEFAULT NULL,
  `departamento_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `departamento_id` (`departamento_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `empleados`
--

INSERT INTO `empleados` (`id`, `fecha_contrato`, `salario`, `departamento_id`) VALUES
(2, '2000-02-10', 1000000.00, NULL),
(4, '2000-02-10', 200.00, NULL),
(6, '2000-10-01', 160.00, NULL),
(10, '0000-00-00', 0.00, NULL),
(19, '1998-01-31', 99999999.99, 1);

-- --------------------------------------------------------

--
-- Table structure for table `emp_pro`
--

DROP TABLE IF EXISTS `emp_pro`;
CREATE TABLE IF NOT EXISTS `emp_pro` (
  `id_empleado` int NOT NULL,
  `id_proyecto` int NOT NULL,
  PRIMARY KEY (`id_empleado`,`id_proyecto`),
  KEY `proyecto_id` (`id_proyecto`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `emp_pro`
--

INSERT INTO `emp_pro` (`id_empleado`, `id_proyecto`) VALUES
(1, 1);

-- --------------------------------------------------------

--
-- Table structure for table `permisos_usuario`
--

DROP TABLE IF EXISTS `permisos_usuario`;
CREATE TABLE IF NOT EXISTS `permisos_usuario` (
  `id` int NOT NULL AUTO_INCREMENT,
  `usuario_id` int DEFAULT NULL,
  `acceso` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `usuario_id` (`usuario_id`)
) ENGINE=MyISAM AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `permisos_usuario`
--

INSERT INTO `permisos_usuario` (`id`, `usuario_id`, `acceso`) VALUES
(7, 2, 'administrador'),
(8, 16, 'empleado'),
(10, 17, 'administrador');

-- --------------------------------------------------------

--
-- Table structure for table `personas`
--

DROP TABLE IF EXISTS `personas`;
CREATE TABLE IF NOT EXISTS `personas` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) DEFAULT NULL,
  `apellido` varchar(100) DEFAULT NULL,
  `correo` varchar(100) DEFAULT NULL,
  `telefono` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `personas`
--

INSERT INTO `personas` (`id`, `nombre`, `apellido`, `correo`, `telefono`) VALUES
(2, 'admin', '', 'arasdf@gmail.com', '950447831'),
(11, 'adminReal', '', '', ''),
(12, 'pepe', 'pepito', '', ''),
(13, 'prubapsw', 'asd', '123as', '123'),
(14, 'asd', 'asd', 'asd', ''),
(10, 'Carlos', 'gutierrez', 'asda@gmail.com', '11111'),
(16, 'empleado', '2', 'empleado@correo.cl', '123'),
(18, 'error', 'asd', 'asd', 'asd'),
(19, 'antonio', 'bonilla', 'araus@123.cl', '950448742'),
(21, 'Camila', 'gutierrez', 'camila@gmail.com', '950447831');

-- --------------------------------------------------------

--
-- Table structure for table `proyectos`
--

DROP TABLE IF EXISTS `proyectos`;
CREATE TABLE IF NOT EXISTS `proyectos` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) DEFAULT NULL,
  `descripcion` text,
  `fecha_inicio` date DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `proyectos`
--

INSERT INTO `proyectos` (`id`, `nombre`, `descripcion`, `fecha_inicio`) VALUES
(1, 'gentenueva', 'prueba', '1998-01-31');

-- --------------------------------------------------------

--
-- Table structure for table `registros_tiempo`
--

DROP TABLE IF EXISTS `registros_tiempo`;
CREATE TABLE IF NOT EXISTS `registros_tiempo` (
  `id` int NOT NULL AUTO_INCREMENT,
  `fecha` date DEFAULT NULL,
  `horas` decimal(5,2) DEFAULT NULL,
  `descripcion` text,
  `empleado_id` int DEFAULT NULL,
  `proyecto_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `empleado_id` (`empleado_id`),
  KEY `proyecto_id` (`proyecto_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `registros_tiempo`
--

INSERT INTO `registros_tiempo` (`id`, `fecha`, `horas`, `descripcion`, `empleado_id`, `proyecto_id`) VALUES
(1, '1998-01-31', 8.00, 'flojera', 4, 1),
(2, '2025-12-15', 8.00, 'dormi todo el dia', 10, 1);

-- --------------------------------------------------------

--
-- Table structure for table `usuarios`
--

DROP TABLE IF EXISTS `usuarios`;
CREATE TABLE IF NOT EXISTS `usuarios` (
  `id` int NOT NULL,
  `clave` varchar(255) DEFAULT NULL,
  `acceso` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `usuarios`
--

INSERT INTO `usuarios` (`id`, `clave`, `acceso`) VALUES
(2, '$2b$12$8xca0Z4hxKiVU4Y2Xj0F6eAJDW2/3OQxjcDPy5puLgeO6wdwVTfvi', NULL),
(16, '$2b$12$vk1GWWdId.cH0d38EOFc0emD3jonasw.QXL8oWJGzNfzPZeBgKSAG', NULL),
(18, '$2b$12$oGcjeYksfL3YfKwt7SZco.xk8MgKC8hu/V/umS12zG9Jvw1L6PHiO', NULL),
(21, '$2b$12$YdZ9uyTxeBMYFLQg.aq5HOnAeQEHLdNshbzUIvm1PbjDGmnij.dJK', NULL);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
