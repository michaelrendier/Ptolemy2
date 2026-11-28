-- phpMyAdmin SQL Dump
-- version 4.6.6deb5
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Jun 25, 2018 at 11:06 PM
-- Server version: 5.7.22-0ubuntu18.04.1
-- PHP Version: 7.2.5-0ubuntu0.18.04.1

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `TESTdb`
--

-- --------------------------------------------------------

--
-- Table structure for table `data_books`
--

CREATE TABLE `data_books` (
  `id` int(11) NOT NULL,
  `bookName` text NOT NULL,
  `bookImages` text NOT NULL,
  `bookRatio` text NOT NULL,
  `bookWidth` text NOT NULL,
  `bookHeight` text NOT NULL,
  `bookPath` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `data_dictionaries`
--

CREATE TABLE `data_dictionaries` (
  `id` int(5) NOT NULL,
  `dictLanguage` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `dictDictionary` mediumtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `dictWordStats` mediumtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `dictLetterStats` mediumtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `data_groups`
--

CREATE TABLE `data_groups` (
  `id` int(5) NOT NULL,
  `groupName` text CHARACTER SET utf8mb4 NOT NULL,
  `groupContents` text CHARACTER SET utf8mb4 NOT NULL,
  `groupHtml` longtext CHARACTER SET utf8mb4 NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `data_images`
--

CREATE TABLE `data_images` (
  `id` int(5) NOT NULL,
  `imageHostname` text,
  `imageDomain` text,
  `imagePath` text NOT NULL,
  `imageName` text NOT NULL,
  `imageType` text NOT NULL,
  `imageExifData` mediumtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `imageSize` text NOT NULL,
  `imageWidth` text NOT NULL,
  `imageHeight` text NOT NULL,
  `imageLocalPath` text NOT NULL,
  `imageLocalName` text NOT NULL,
  `imageThumbnail` text NOT NULL,
  `imageSection` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `imageCategory` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `data_pdfs`
--

CREATE TABLE `data_pdfs` (
  `id` int(5) NOT NULL,
  `pdfDomain` text,
  `pdfHostname` text,
  `pdfPath` text NOT NULL,
  `pdfName` text NOT NULL,
  `pdfPages` text NOT NULL,
  `pdfContent` text NOT NULL,
  `pdfSize` text NOT NULL,
  `pdfWidth` text NOT NULL,
  `pdfHeight` text NOT NULL,
  `pdfLocalPath` text NOT NULL,
  `pdfLocalName` text NOT NULL,
  `pdfPrefix` text NOT NULL,
  `pdfTextFile` text NOT NULL,
  `pdfHtmlFile` text NOT NULL,
  `pdfXmlFile` text NOT NULL,
  `pdfThumbnail` text NOT NULL,
  `pdfContactPrint` text NOT NULL,
  `pdfImages` mediumtext NOT NULL,
  `pdfModDate` text,
  `pdfSubject` text,
  `pdfTitle` text,
  `pdfAuthor` text,
  `pdfPCXViewerInfo` text,
  `pdfProducer` text,
  `pdfCreator` text,
  `pdfCreationDate` text,
  `pdfSection` text NOT NULL,
  `pdfCategory` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `data_python_apis`
--

CREATE TABLE `data_python_apis` (
  `id` int(5) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `data_words`
--

CREATE TABLE `data_words` (
  `id` int(11) NOT NULL,
  `wordWord` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `wordCount` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `wordGrammer` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `wordConjugation` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `wordRoot` text COLLATE utf8mb4_unicode_ci,
  `wordPrecursors` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `wordPostcursors` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `wordTense` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `wordMood` text COLLATE utf8mb4_unicode_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `JARVIS_categories`
--

CREATE TABLE `JARVIS_categories` (
  `id` int(5) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `JARVIS_codeLists`
--

CREATE TABLE `JARVIS_codeLists` (
  `id` int(6) NOT NULL,
  `codeListVar` text NOT NULL,
  `codeListList` text NOT NULL,
  `codeListFile` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `JARVIS_dependencies`
--

CREATE TABLE `JARVIS_dependencies` (
  `id` int(5) NOT NULL,
  `type` varchar(9) NOT NULL,
  `name` varchar(40) NOT NULL,
  `info` tinytext NOT NULL,
  `install` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `JARVIS_dirTree`
--

CREATE TABLE `JARVIS_dirTree` (
  `id` int(5) NOT NULL,
  `childName` varchar(20) NOT NULL,
  `childPath` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `JARVIS_notes`
--

CREATE TABLE `JARVIS_notes` (
  `id` int(25) NOT NULL,
  `type` varchar(15) NOT NULL,
  `note` varchar(325) NOT NULL,
  `priority` varchar(5) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `JARVIS_scripts`
--

CREATE TABLE `JARVIS_scripts` (
  `id` int(11) NOT NULL,
  `scriptsFileName` tinytext CHARACTER SET utf8mb4 NOT NULL,
  `scriptsFileContents` longtext CHARACTER SET utf8mb4 NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Table structure for table `JARVIS_searchList`
--

CREATE TABLE `JARVIS_searchList` (
  `id` int(5) NOT NULL,
  `searchSite` varchar(40) NOT NULL,
  `searchUrl` varchar(100) NOT NULL,
  `searchId` text NOT NULL,
  `searchClass` text NOT NULL,
  `searchSanitize` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `JARVIS_sections`
--

CREATE TABLE `JARVIS_sections` (
  `id` int(5) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

-- --------------------------------------------------------

--
-- Table structure for table `SERVER_dependencies`
--

CREATE TABLE `SERVER_dependencies` (
  `id` int(5) NOT NULL,
  `type` varchar(9) NOT NULL,
  `name` varchar(40) NOT NULL,
  `info` tinytext NOT NULL,
  `install` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `data_dictionaries`
--
ALTER TABLE `data_dictionaries`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `data_images`
--
ALTER TABLE `data_images`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `id` (`id`);

--
-- Indexes for table `data_pdfs`
--
ALTER TABLE `data_pdfs`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `id` (`id`);

--
-- Indexes for table `data_python_apis`
--
ALTER TABLE `data_python_apis`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `data_words`
--
ALTER TABLE `data_words`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `JARVIS_categories`
--
ALTER TABLE `JARVIS_categories`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `JARVIS_codeLists`
--
ALTER TABLE `JARVIS_codeLists`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `JARVIS_dependencies`
--
ALTER TABLE `JARVIS_dependencies`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `id` (`id`);

--
-- Indexes for table `JARVIS_dirTree`
--
ALTER TABLE `JARVIS_dirTree`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `id` (`id`);

--
-- Indexes for table `JARVIS_notes`
--
ALTER TABLE `JARVIS_notes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `id` (`id`);

--
-- Indexes for table `JARVIS_scripts`
--
ALTER TABLE `JARVIS_scripts`
  ADD UNIQUE KEY `id` (`id`);

--
-- Indexes for table `JARVIS_searchList`
--
ALTER TABLE `JARVIS_searchList`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `JARVIS_sections`
--
ALTER TABLE `JARVIS_sections`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `SERVER_dependencies`
--
ALTER TABLE `SERVER_dependencies`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `id` (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `data_dictionaries`
--
ALTER TABLE `data_dictionaries`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;
--
-- AUTO_INCREMENT for table `data_images`
--
ALTER TABLE `data_images`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;
--
-- AUTO_INCREMENT for table `data_pdfs`
--
ALTER TABLE `data_pdfs`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;
--
-- AUTO_INCREMENT for table `data_python_apis`
--
ALTER TABLE `data_python_apis`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT;
--
-- AUTO_INCREMENT for table `data_words`
--
ALTER TABLE `data_words`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;
--
-- AUTO_INCREMENT for table `JARVIS_categories`
--
ALTER TABLE `JARVIS_categories`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT;
--
-- AUTO_INCREMENT for table `JARVIS_codeLists`
--
ALTER TABLE `JARVIS_codeLists`
  MODIFY `id` int(6) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;
--
-- AUTO_INCREMENT for table `JARVIS_dependencies`
--
ALTER TABLE `JARVIS_dependencies`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=157;
--
-- AUTO_INCREMENT for table `JARVIS_dirTree`
--
ALTER TABLE `JARVIS_dirTree`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=29;
--
-- AUTO_INCREMENT for table `JARVIS_notes`
--
ALTER TABLE `JARVIS_notes`
  MODIFY `id` int(25) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;
--
-- AUTO_INCREMENT for table `JARVIS_scripts`
--
ALTER TABLE `JARVIS_scripts`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;
--
-- AUTO_INCREMENT for table `JARVIS_searchList`
--
ALTER TABLE `JARVIS_searchList`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;
--
-- AUTO_INCREMENT for table `JARVIS_sections`
--
ALTER TABLE `JARVIS_sections`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT;
--
-- AUTO_INCREMENT for table `SERVER_dependencies`
--
ALTER TABLE `SERVER_dependencies`
  MODIFY `id` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
