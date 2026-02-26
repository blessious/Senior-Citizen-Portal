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
  `first_name` varchar(50) NOT NULL,
  `last_name` varchar(50) NOT NULL,
  `suffix` varchar(50) NOT NULL,
  `middle_name` varchar(50) NOT NULL,
  `gender` varchar(45) NOT NULL,
  `address` varchar(50) NOT NULL,
  `birthday` date NOT NULL,
  `age` varchar(45) DEFAULT NULL,
  `sss` varchar(50) DEFAULT NULL,
  `gsis` varchar(50) DEFAULT NULL,
  `social_pension` varchar(50) DEFAULT NULL,
  `id_no` varchar(50) NOT NULL,
  `indigent` enum('Yes','No') DEFAULT NULL,
  `status` enum('LIVING','DECEASED','TRANSFERRED') NOT NULL,
  `hidden` tinyint(1) DEFAULT '0',
  `id_pic` varchar(100) DEFAULT NULL,
  `signature` varchar(100) DEFAULT NULL,
  `age_range` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`,`first_name`,`last_name`,`suffix`,`middle_name`,`gender`,`address`,`birthday`,`id_no`,`status`)
) ENGINE=InnoDB AUTO_INCREMENT=59 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `senior_citizens`
--

LOCK TABLES `senior_citizens` WRITE;
/*!40000 ALTER TABLE `senior_citizens` DISABLE KEYS */;
INSERT INTO `senior_citizens` VALUES (10,'asdas','asd','asd','asd','Male','Agot','1999-10-19','24','asd','asd','asd','123','Yes','LIVING',1,NULL,NULL,'60-69'),(11,'TEST edited','TEST edited','TEST','TEST','Female','Balagasan','1876-03-16','148','148','LIVING','LIVING','last edited','Yes','TRANSFERRED',0,NULL,NULL,'70-79'),(12,'yukyuk edited','ghjm edited',' edited','kuy edited','Male','Hinapulan','1888-03-15','136','136edited','LIVINGedited','kuyedited','test ulit','Yes','LIVING',1,NULL,NULL,'80-89'),(13,'asdsa','asd','asdas','asd','Male','Agot','1888-04-17','136','asd','asda','asdas','test filter','Yes','LIVING',0,NULL,NULL,'90-99'),(14,'Bless','Landoy','','Tarriela','Male','Amoingon','1999-10-19','24','SSS','GSIS','aaa','325','No','LIVING',1,NULL,NULL,'100-109'),(15,'Calendar EDITED','Pop Up EDITED','Test EDITED','Test EDIUTED','Male','Balogo','1999-10-19','24','24 EDIT','LIVING EDITED','GSIS EDITED','9999 EDITED','Yes','LIVING',0,NULL,NULL,NULL),(16,'Change ','Birthday ','Format','Test','Male','Tabi','1999-10-19','24','SSS','GSIS','SP','5555','Yes','LIVING',0,NULL,NULL,NULL),(17,'ID ','Pic ','Test ','With','Female','Agot','1999-10-19','24','Signature','GSIS','GSIS','9999','Yes','DECEASED',0,NULL,NULL,NULL),(18,'TEST','TEST','TESTT','TEST','Male','Tabi','1999-12-28','24','TEST','TEST','TSET','TEST','No','LIVING',0,NULL,NULL,NULL),(19,'gggg','ggg','ggg','ggg','Male','Amoingon','1999-12-28','24','gg','ggg','ggg','4234t','Yes','LIVING',0,NULL,NULL,NULL),(20,'ggg','gg','ggg','gg','Male','Apitong','2000-01-01','24','gg','gegre','ergerg','123123','Yes','LIVING',0,NULL,NULL,NULL),(30,'adsasd','asdas','asdasd','asdasd','Female','Apitong','2000-01-05','24','asd','asd','asdasd','53245252235235','No','LIVING',0,NULL,NULL,NULL),(31,'ID ','PIC','SIGNATURE ','TEST','Female','Sabong','2000-01-04','24','TEST','TEST','TEST','78921982487','No','LIVING',0,NULL,NULL,NULL),(32,'test','bahay','test','bahay','Male','Balaring','2000-02-07','24','test','test','test','bahay','No','DECEASED',0,NULL,NULL,NULL),(33,'BAHAY ','BAHAY','BAHAY',' BAHAY','Female','Balagasan','2000-01-04','24','BNAHAE','HAERH','HERH','test BAHAY ','Yes','LIVING',0,NULL,NULL,NULL),(34,'test','test','testt','testset','Male','Apitong','2000-01-01','24','tes','tes','set','test','Yes','LIVING',0,NULL,NULL,NULL),(35,'duplicate check','duplicate check','duplicate check','duplicate check','Female','Agot','2000-02-14','24','duplicate check','duplicate check','duplicate check','11','No','DECEASED',0,NULL,NULL,NULL),(36,'Bless','Landoy','asf','asf','Male','Agumaymayan','2000-01-01','24','asf','asf','asf','2222','Yes','LIVING',0,NULL,NULL,NULL),(37,'asdasd','asd','asd','asd','Male','Amoingon','2000-02-01','24','asd','asda','asdas','132','No','DECEASED',0,NULL,NULL,NULL),(38,'asdas','dsaddsa','dsad','dsa','Male','Agot','2000-01-01','24','dasdsa','dasdsa','dsadsa','dsaasd','No','DECEASED',0,NULL,NULL,NULL),(39,'jytj','dfsa','hdfhgf','fasd','Male','Apitong','2000-01-01','24','hgfdh','dfgh','dfgh','hrt','Yes','LIVING',0,NULL,NULL,NULL),(40,'raf','h','shsfd','fdsh','Male','Agot','2000-01-01','24','hsdf','hsfdh','sdfh','hdfgh','Yes','LIVING',0,NULL,NULL,NULL),(41,'shfdf','hfsdh','sdfhsdf','sdfh','Male','Agot','2000-01-01','24','hfsd','hsfd','hsdfh','hsdfh','Yes','LIVING',0,NULL,NULL,NULL),(42,'ASD','ASD','ASD','ASD','Male','Agot','2000-01-01','24','ASD','ASD','ASD','DAS','Yes','LIVING',0,NULL,NULL,NULL),(43,'First name edited 23','Last name edited 23','Suffix edited 23','Middle name EDITED 23','Female','Tumagabok','1999-10-19','24','SSS EDITED  2 3','GSIS EDITED 23','Social Pension EDITED','ID No. edited 23','No','TRANSFERRED',0,NULL,NULL,NULL),(44,'asdasd','asderg','asdgre','asdgre','Male','Agot','2000-01-01','24','asd','asd','asd','asdasdr','Yes','LIVING',0,NULL,NULL,NULL),(45,'pic','pic','pic','ppic','Male','Agot','2000-01-01','24','g','gg','gg','pic','Yes','LIVING',0,NULL,NULL,NULL),(46,'nfg','nfg','fngn','fgn','Male','Agot','2000-01-01','24','vbn','vbn','vbn','nnnfg','Yes','LIVING',0,NULL,NULL,NULL),(47,'h.j','.hj','.hj','.jh','Male','Agot','2000-01-01','24','.jh','hj.','hj.',',.hjhjk','Yes','LIVING',0,NULL,NULL,NULL),(48,'ncv','cvn','','cvn','Male','Agot','2000-01-01','24','cvn','cvn','cvn','nbd','Yes','LIVING',0,NULL,NULL,NULL),(50,'hndf2','mkgh2','khmf2','ghkm,2','Male','Amoingon','2000-01-01','24','mgh','mgh','ghm','m,hgj 2','Yes','LIVING',0,NULL,NULL,NULL),(51,'kghj','kgh','kgh','ghk','Male','Agot','2000-01-01','24','ghk','ghk','ghk','kjtyku','Yes','LIVING',0,NULL,NULL,NULL),(52,'pic test','pic test','pic test','pic test','Male','Agot','2000-01-01','24','pic test','pic test','pic test','pic test','Yes','LIVING',1,NULL,NULL,NULL),(53,'path test','path test','path test','path test','Male','Agot','2000-01-01','24','path test','path test','path test','path test','Yes','LIVING',1,NULL,NULL,NULL),(54,'path','path','path','path','Male','Agot','2000-01-01','24','path','path','path','path','Yes','LIVING',1,NULL,NULL,NULL),(55,'path path','path path','path path','path path','Male','Agot','2000-01-01','24','path path','path path','path path','path path','Yes','LIVING',1,NULL,NULL,NULL),(56,'AGE','AGE','AGE','AGE','Male','Agot','1963-04-18','61','AGE','AGE','AGE','AGE','Yes','LIVING',0,NULL,NULL,NULL),(57,'70','70','70','70','Female','Agumaymayan','1952-05-14','72','70','70','70','70','Yes','LIVING',0,NULL,NULL,NULL),(58,'FISTTT NAME','LASTT NAME','SUFFIXX ','MIDDLE NAMEE','Male','Agot','2000-01-01','24','SSSSS','GSISSSS','SOC PEENN','ID NO','Yes','LIVING',0,NULL,NULL,NULL);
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

-- Dump completed on 2024-09-23 21:54:15
