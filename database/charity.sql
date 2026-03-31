/*
SQLyog Community v13.3.0 (64 bit)
MySQL - 10.4.32-MariaDB : Database - charity
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`charity` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci */;

USE `charity`;

/*Table structure for table `account` */

DROP TABLE IF EXISTS `account`;

CREATE TABLE `account` (
  `id` int(55) NOT NULL AUTO_INCREMENT,
  `name` varchar(444) DEFAULT NULL,
  `email` varchar(444) DEFAULT NULL,
  `mno` varchar(444) DEFAULT NULL,
  `password` varchar(444) DEFAULT NULL,
  `description` varchar(444) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `account` */

insert  into `account`(`id`,`name`,`email`,`mno`,`password`,`description`) values 
(1,'Peter','peter@gmail.com','908654321','peter@gmail.com','sss'),
(2,'anitha','anitha@gmail.com','9087654321','anitha@gmail.com','I love all the perble'),
(3,'suba','suba@gmail.com','9087654321','suba@gmail.com','I want to help peoble');

/*Table structure for table `catagory` */

DROP TABLE IF EXISTS `catagory`;

CREATE TABLE `catagory` (
  `id` int(100) NOT NULL AUTO_INCREMENT,
  `name` varchar(444) DEFAULT NULL,
  `description` varchar(444) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `catagory` */

insert  into `catagory`(`id`,`name`,`description`) values 
(1,'Dress','We have more children so need dress for small children'),
(3,'Food','Food details'),
(5,'Education','Save Study '),
(6,'Fund','Donation for build Constructoin');

/*Table structure for table `charity` */

DROP TABLE IF EXISTS `charity`;

CREATE TABLE `charity` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `username` varchar(100) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `license_number` varchar(100) DEFAULT NULL,
  `address` text DEFAULT NULL,
  `certificate` varchar(255) DEFAULT NULL,
  `num_children` int(11) DEFAULT NULL,
  `age_group` varchar(50) DEFAULT NULL,
  `access_status` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `charity` */

insert  into `charity`(`id`,`name`,`email`,`username`,`password`,`phone`,`license_number`,`address`,`certificate`,`num_children`,`age_group`,`access_status`) values 
(1,'Blessy','Blessy@gmail.com','Blessy@gmail.com','Blessy@gmail.com','9087654321','12345678901','4/397, kamaraj nagar','1.png',23,'10','Active'),
(2,'annai foundation','annai@gmail.com','annai@gmail.com','annai@gmail.com','9087654322','12345678301','4/397, kamaraj nagar','diagram-export-09-01-2026-18_07_21.png',89,'10','Active');

/*Table structure for table `donateinfo` */

DROP TABLE IF EXISTS `donateinfo`;

CREATE TABLE `donateinfo` (
  `id` int(222) NOT NULL AUTO_INCREMENT,
  `volunteerId` varchar(222) DEFAULT NULL,
  `Postid` varchar(222) DEFAULT NULL,
  `description` varchar(222) DEFAULT NULL,
  `datetimeinfo` varchar(222) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `donateinfo` */

insert  into `donateinfo`(`id`,`volunteerId`,`Postid`,`description`,`datetimeinfo`) values 
(1,'1','1','I have to Donate Dress related Donation','2025-05-21 15:03:10'),
(3,'2','4','I am very happy to teach students','2025-05-23 12:21:44'),
(4,'3','5','I have to provide cement, chully.','2026-02-13 20:46:26'),
(5,'3','6','I will come and donate','2026-03-18 02:08:51'),
(6,'2','7','I can donate 3 dress','2026-03-18 02:12:32');

/*Table structure for table `postinfo` */

DROP TABLE IF EXISTS `postinfo`;

CREATE TABLE `postinfo` (
  `id` int(55) NOT NULL AUTO_INCREMENT,
  `title` varchar(888) DEFAULT NULL,
  `postdetails` varchar(666) DEFAULT NULL,
  `catagory` varchar(55) DEFAULT NULL,
  `datetimeinfo` varchar(555) DEFAULT NULL,
  `orphange_id` varchar(555) DEFAULT NULL,
  `orphange_name` varchar(555) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `postinfo` */

insert  into `postinfo`(`id`,`title`,`postdetails`,`catagory`,`datetimeinfo`,`orphange_id`,`orphange_name`) values 
(1,'Dress','We need Drees for 40 students','Dress','2025-05-20 18:00:50',NULL,NULL),
(2,'Book Need','we have 12 th related student eductaion book as tamil, engllish','Education','2025-05-21 17:54:07',NULL,NULL),
(3,'Tutor Need','10th class tamil tutor need','Education','2025-05-21 17:54:54',NULL,NULL),
(4,'Tutor Need','1-6th tutor need for student guidlin\r\n1. Tamil\r\n2. English','Education','2025-05-23 12:20:35',NULL,NULL),
(5,'Construction Related Fund','We are construct one home for helpless child. so need fund. Cement.','Fund','2026-02-13 20:44:26',NULL,NULL),
(6,'Cloth','50 People need some cloth','Dress','2026-03-18 01:38:02','1','Blessy'),
(7,'Cloth','Need 10 Dress for 5 age child','Dress','2026-03-18 02:11:25','2','annai foundation');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
