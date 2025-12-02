-- DiSy Statistics Database Setup and Import Script
-- Usage: mysql -u root -pDiSy < db.sql

-- Create database if not exists
CREATE DATABASE IF NOT EXISTS `disy_statistics` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `disy_statistics`;

-- Create table if not exists
CREATE TABLE IF NOT EXISTS `tblStatistics` (
  `statistics_id` int(11) NOT NULL AUTO_INCREMENT,
  `aantalArtsenMetRecenteBehandeling` int(11) DEFAULT NULL,
  `Klant` varchar(255) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci DEFAULT NULL,
  `DatabaseVersie` double DEFAULT NULL,
  `FrontendVersie` double DEFAULT NULL,
  `AccessVersion` varchar(100) DEFAULT NULL,
  `WindowsVersionDescription` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci DEFAULT NULL,
  `UserCount` int(11) DEFAULT NULL,
  `AgendaTonen` tinyint(1) NOT NULL DEFAULT 0,
  `AgendaNieuweStijl` tinyint(1) NOT NULL DEFAULT 0,
  `AgendaAfspraakstadiumTonen` tinyint(1) NOT NULL DEFAULT 0,
  `AgendaMMKnopTonen` tinyint(1) NOT NULL DEFAULT 0,
  `AgendaLocatieselectieTonen` tinyint(1) NOT NULL DEFAULT 0,
  `AgendaWerktijden` tinyint(1) NOT NULL DEFAULT 0,
  `MeerInfoTabTonen` tinyint(1) NOT NULL DEFAULT 0,
  `DOTTabTonen` tinyint(1) NOT NULL DEFAULT 0,
  `ReceptenTonen` tinyint(1) NOT NULL DEFAULT 0,
  `TabNietVerzekerdeZorgTonen` tinyint(1) NOT NULL DEFAULT 0,
  `TabHuidtherapieTonen` tinyint(1) NOT NULL DEFAULT 0,
  `TabGGZTonen` tinyint(1) NOT NULL DEFAULT 0,
  `TabFotoTonen` tinyint(1) NOT NULL DEFAULT 0,
  `TabDureGeneesmiddelenTonen` tinyint(1) NOT NULL DEFAULT 0,
  `TabMedicatieprofielTonen` tinyint(1) NOT NULL DEFAULT 0,
  `ModuleVragenlijst` tinyint(1) NOT NULL DEFAULT 0,
  `ModuleZIB` tinyint(1) NOT NULL DEFAULT 0,
  `ModuleEDISend` tinyint(1) NOT NULL DEFAULT 0,
  `ModuleEDIReceive` tinyint(1) NOT NULL DEFAULT 0,
  `PasfotoViaWebcam` tinyint(1) NOT NULL DEFAULT 0,
  `MedicijnbundelTonen` tinyint(1) NOT NULL DEFAULT 0,
  `PasfotoTonen` tinyint(1) NOT NULL DEFAULT 0,
  `WIDSBVZControleViaWebService` tinyint(1) NOT NULL DEFAULT 0,
  `ExportPatient` tinyint(1) NOT NULL DEFAULT 0,
  `DocumentatietypeTonen` tinyint(1) NOT NULL DEFAULT 0,
  `FacturenOpPapierInBatch` tinyint(1) NOT NULL DEFAULT 0,
  `PopupTonen` tinyint(1) NOT NULL DEFAULT 0,
  `StickersAfdrukken` tinyint(1) NOT NULL DEFAULT 0,
  `ModuleWebcam` tinyint(1) NOT NULL DEFAULT 0,
  `ModuleOnlineAgenda` tinyint(1) NOT NULL DEFAULT 0,
  `ModuleWijzigingsverzoek` tinyint(1) NOT NULL DEFAULT 0,
  `ModuleNotify` tinyint(1) NOT NULL DEFAULT 0,
  `VerslagRichText` tinyint(1) NOT NULL DEFAULT 0,
  `IntegratieWebCount` int(11) DEFAULT NULL,
  `IntegratieNoWebCount` int(11) DEFAULT NULL,
  `MedewerkerArtsCount` int(11) DEFAULT NULL,
  `MedewerkerGeenArtsCount` int(11) DEFAULT NULL,
  `BackendType` varchar(15) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci DEFAULT NULL,
  `Statistics_datum_en_tijd` timestamp NOT NULL DEFAULT current_timestamp(),
  `IPAddress` varchar(15) DEFAULT NULL,
  `SQLServerVersion` varchar(128) DEFAULT NULL,
  `SpecialismeCount` int(11) DEFAULT 0,
  `VerwijzingCount365` int(11) DEFAULT 0,
  PRIMARY KEY (`statistics_id`),
  KEY `Klant` (`Klant`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- Verify the setup
SELECT COUNT(*) AS total_rows FROM tblStatistics;
