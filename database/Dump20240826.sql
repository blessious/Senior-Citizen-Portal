-- MySQL dump 10.13  Distrib 8.0.38, for Win64 (x86_64)
--
-- Host: localhost    Database: db_senior
-- ------------------------------------------------------
-- Server version	8.0.39

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `senior_citizens`
--

DROP TABLE IF EXISTS `senior_citizens`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `senior_citizens` (
  `id` int NOT NULL AUTO_INCREMENT,
  `first_name` varchar(255) NOT NULL,
  `last_name` varchar(255) NOT NULL,
  `suffix` varchar(50) DEFAULT NULL,
  `middle_name` varchar(255) NOT NULL,
  `gender` varchar(45) NOT NULL,
  `address` varchar(255) NOT NULL,
  `birthday` date NOT NULL,
  `age` varchar(45) NOT NULL,
  `sss` varchar(50) DEFAULT NULL,
  `gsis` varchar(50) DEFAULT NULL,
  `social_pension` varchar(50) DEFAULT NULL,
  `id_no` varchar(50) NOT NULL,
  `indigent` enum('Yes','No') NOT NULL,
  `status` enum('LIVING','DECEASED','TRANSFERRED') NOT NULL,
  PRIMARY KEY (`id`,`first_name`,`last_name`,`middle_name`,`birthday`,`age`,`id_no`,`indigent`,`status`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `senior_citizens`
--

LOCK TABLES `senior_citizens` WRITE;
/*!40000 ALTER TABLE `senior_citizens` DISABLE KEYS */;
INSERT INTO `senior_citizens` VALUES (1,'Blessious Joseph','Landoy','aaa','Tarriela','','Amoingon, Boac, Marinduque','1999-10-19','24','aaa','aaaa','aaa','aaa','No','LIVING'),(2,'test','test','test','test','','test','1999-10-19','24','aaa','aa','aa','aa','No','LIVING'),(7,'Blessious','Landoy','','Tarriela','','Amoingon','1999-10-19','24','SSS ko','GSIS KO','Social Pension Ko','1234','Yes','LIVING'),(8,'Bless ','New ','new','new ','','Balagasan','2024-10-19','-1','new','new','new','123445','No','LIVING'),(9,'asd','asd','asd','asd','Male','Apitong','2024-08-26','-1','asd','asd','asd','asd','Yes','LIVING'),(10,'asdas','asd','asd','asd','Male','Agot','1999-10-19','24','asd','asd','asd','123','Yes','LIVING'),(11,'TEST','TEST','TEST','TEST','Female','Balagasan','1876-03-16','148','TEST','TEST','TEST','last','No','TRANSFERRED'),(12,'yukyuk','ghjm','mhuy','kuy','Male','Mainit','1888-03-15','136','kuy','kuy','uyk','test ulit','Yes','LIVING'),(13,'asdsa','asd','asdas','asd','Male','Agot','1888-04-17','136','asd','asda','asdas','test filter','Yes','LIVING');
/*!40000 ALTER TABLE `senior_citizens` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `senior_info`
--

DROP TABLE IF EXISTS `senior_info`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `senior_info` (
  `idNo` int NOT NULL,
  `firstName` varchar(45) NOT NULL,
  `lastName` varchar(45) DEFAULT NULL,
  `suffix` varchar(45) DEFAULT NULL,
  `birthday` varchar(45) DEFAULT NULL,
  `address` varchar(45) DEFAULT NULL,
  `age` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`idNo`),
  UNIQUE KEY `idNo_UNIQUE` (`idNo`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `senior_info`
--

LOCK TABLES `senior_info` WRITE;
/*!40000 ALTER TABLE `senior_info` DISABLE KEYS */;
INSERT INTO `senior_info` VALUES (1,'asdasd','asdasd','asd','asd','asd',NULL),(2,'Landoy','Blessious Joseph','sad','10/19/1999','Amoingon, Boac, Marinduque',NULL),(4,'asdasd','asdasd','asd','asd','asd',NULL);
/*!40000 ALTER TABLE `senior_info` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL,
  `username` varchar(45) NOT NULL,
  `password` varchar(45) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `id_UNIQUE` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin','1234');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2024-08-26 21:09:59
