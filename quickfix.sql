-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jun 02, 2025 at 11:40 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `quickfix`
--

-- --------------------------------------------------------

--
-- Table structure for table `mechreg`
--

CREATE TABLE `mechreg` (
  `id` int(100) NOT NULL,
  `firstname` varchar(100) NOT NULL,
  `lastname` varchar(100) NOT NULL,
  `dob` varchar(100) NOT NULL,
  `gender` varchar(100) NOT NULL,
  `phone` varchar(100) NOT NULL,
  `mail` varchar(100) NOT NULL,
  `address1` varchar(100) NOT NULL,
  `address2` varchar(100) NOT NULL,
  `zipcode` varchar(100) NOT NULL,
  `city` varchar(100) NOT NULL,
  `state` varchar(100) NOT NULL,
  `country` varchar(100) NOT NULL,
  `expert_in` varchar(100) NOT NULL,
  `license` varchar(100) NOT NULL,
  `yearsofexp` varchar(100) NOT NULL,
  `otherservices` varchar(100) NOT NULL,
  `businessname` varchar(100) NOT NULL,
  `taxid` varchar(100) NOT NULL,
  `requeststatus` varchar(100) NOT NULL,
  `userID` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `status` varchar(20) NOT NULL,
  `profilepicture` varchar(100) NOT NULL,
  `blockstatus` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `mechreg`
--

INSERT INTO `mechreg` (`id`, `firstname`, `lastname`, `dob`, `gender`, `phone`, `mail`, `address1`, `address2`, `zipcode`, `city`, `state`, `country`, `expert_in`, `license`, `yearsofexp`, `otherservices`, `businessname`, `taxid`, `requeststatus`, `userID`, `password`, `status`, `profilepicture`, `blockstatus`) VALUES
(2, 'abiesh kumar', 's', '2002-08-16', 'male', '9853368254', 'abiesh@gmail.com', '65, NSR road', 'saibaba colony', '641011', 'coimbatore', 'Tamil Nadu', 'India', '2 wheeler', 'li.jpeg', '2', 'Roadside Assistance ', 'AK automobiles', 'PLMK123654', 'approved', 'MECH0002', '123456789', '', 'mech1.jpg', ''),
(3, 'naveenkumar', 'S', '2000-11-11', 'male', '9500523719', 'naveenactive2798@gmail.com', 'Erode', 'saibaba colony', '638004', 'coimbatore', 'Tamil Nadu', 'India', '2 wheeler', 'li.jpeg', '4', 'Roadside Assistance ', 'naveen automobiles', 'FCVN234312', 'approved', 'MECH0003', 'nave9698', 'booked', 'mech2.jpg', '');

-- --------------------------------------------------------

--
-- Table structure for table `prizes`
--

CREATE TABLE `prizes` (
  `id` int(11) NOT NULL,
  `flattire` varchar(50) NOT NULL,
  `overheating_engine` varchar(100) NOT NULL,
  `break_failure` varchar(100) NOT NULL,
  `battery_issue` varchar(100) NOT NULL,
  `electrical_issues` varchar(100) NOT NULL,
  `fluid_leaks` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `prizes`
--

INSERT INTO `prizes` (`id`, `flattire`, `overheating_engine`, `break_failure`, `battery_issue`, `electrical_issues`, `fluid_leaks`) VALUES
(1, '100', '200', '350', '500', '300', '150');

-- --------------------------------------------------------

--
-- Table structure for table `problem`
--

CREATE TABLE `problem` (
  `id` int(100) NOT NULL,
  `userid` varchar(100) NOT NULL,
  `mechanicid` varchar(100) NOT NULL,
  `userstatus` varchar(100) NOT NULL,
  `problem1` varchar(100) NOT NULL,
  `problem2` varchar(500) NOT NULL,
  `stuckedarea` varchar(100) NOT NULL,
  `username` varchar(100) NOT NULL,
  `mechname` varchar(100) NOT NULL,
  `mechstatus` varchar(100) NOT NULL,
  `paymethod` varchar(50) NOT NULL,
  `price` varchar(100) NOT NULL,
  `ninetypercent` varchar(100) NOT NULL,
  `tenpercent` varchar(100) NOT NULL,
  `finalstatus` varchar(50) NOT NULL,
  `comments` varchar(1000) NOT NULL,
  `stars` varchar(10) NOT NULL,
  `requestedtime` varchar(100) NOT NULL,
  `acceptedtime` varchar(100) NOT NULL,
  `finishedtime` varchar(100) NOT NULL,
  `upiid` varchar(100) NOT NULL,
  `cardnumber` varchar(100) NOT NULL,
  `cvv` varchar(100) NOT NULL,
  `validdate` varchar(100) NOT NULL,
  `cancelreason` varchar(500) NOT NULL,
  `mechspl` varchar(50) NOT NULL,
  `vehiclemodel` varchar(100) NOT NULL,
  `reassign` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `problem`
--

INSERT INTO `problem` (`id`, `userid`, `mechanicid`, `userstatus`, `problem1`, `problem2`, `stuckedarea`, `username`, `mechname`, `mechstatus`, `paymethod`, `price`, `ninetypercent`, `tenpercent`, `finalstatus`, `comments`, `stars`, `requestedtime`, `acceptedtime`, `finishedtime`, `upiid`, `cardnumber`, `cvv`, `validdate`, `cancelreason`, `mechspl`, `vehiclemodel`, `reassign`) VALUES
(7, '1', '2', '', 'fluid_leaks', 'None', 'saibaba colony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'NetBanking', '150', '135', '15', 'solved', 'aweosme', '4', '2024-09-30 12:47:26', '2024-09-30 12:52:59', '30-09-2024 13:08:34', '', '', '', '', '', '', 'KTM', ''),
(9, '1', '2', '', 'fluid_leaks', 'None', 'saibaba colony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'NetBanking', '150', '135', '15', 'solved', 'good work', '3', '2024-09-30 14:38:18', '2024-09-30 14:38:33', '30-09-2024 14:38:59', '', '', '', '', '', '', 'pulsar 150', ''),
(10, '1', '2', '', 'battery_issue', 'None', 'saibaba colony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'UPI', '500', '450', '50', 'solved', 'poor', '2', '2024-09-30 14:47:15', '2024-09-30 14:47:36', '30-09-2024 14:48:05', '', '', '', '', '', '', 'R15', ''),
(11, '3', '2', '', 'break_failure', 'None', 'saibaba colony', 'vairaprakash', 'abieshkumar', 'accepted', 'NetBanking', '350', '315', '35', 'solved', 'good work', '4', '2024-09-30 14:50:37', '2024-09-30 14:50:45', '30-09-2024 14:52:00', '', '', '', '', '', '', 'Yamaha', ''),
(12, '3', '3', '', 'battery_issue', 'None', 'saibaba colony', 'vairaprakash', 'abieshkumar', 'accepted', 'NetBanking', '500', '450', '50', 'solved', 'great work', '5', '2024-09-30 15:54:33', '2024-09-30 16:01:30', '30-09-2024 16:10:09', '', '', '', '', '', '', 'NS 200', ''),
(14, '3', '2', 'cancelled', 'break_failure', 'None', 'saibaba colony', 'vairaprakash', 'abieshkumar', '', 'NetBanking', '350', '315', '35', '', '', '', '2024-09-30 16:19:57', '', '', '', '', '', '', '', '', '', ''),
(15, '3', '2', 'cancelled', 'flattire', 'None', 'saibaba colony', 'vairaprakash', 'abieshkumar', '', 'NetBanking', '100', '90', '10', '', '', '', '2024-09-30 17:10:28', '', '', '', '', '', '', '', '', 'Yamaha ', ''),
(16, '1', '2', '', 'break_failure', 'None', 'saibaba colony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'UPI', '350', '315', '35', 'solved', 'nice job', '5', '2024-10-02 00:29:31', '2024-10-02 12:04:45', '02-10-2024 12:05:39', '', '', '', '', '', '', 'Honda shine', ''),
(17, '1', '2', '', 'battery_issue', 'None', 'saibaba colony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'NetBanking', '500', '450', '50', 'solved', 'good service', '4', '2024-10-02 14:30:08', '2024-10-02 14:30:45', '02-10-2024 14:31:39', '', '', '', '', '', '', 'pulsar 150', ''),
(18, '1', '2', '', 'flattire', 'None', 'saibabacolony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'UPI', '100', '90', '10', 'solved', 'hgfd', '5', '2024-10-02 15:19:34', '2024-10-02 15:21:42', '02-10-2024 15:25:18', '', '', '', '', '', '', 'Royal Enfield', ''),
(21, '1', '2', '', 'battery_issue', 'None', 'saibaba colony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'None', '500', '450', '50', 'solved', 'goodd', '3', '2024-10-03 13:13:33', '2024-10-03 14:26:43', '03-10-2024 14:30:15', '500', '987654321', '256', '15/30', '', '', 'Honda shine', ''),
(22, '1', '2', '', 'overheating_engine', 'None', 'saibabacolony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'None', '200', '180', '20', 'solved', 'fabulous', '5', '03-10-2024 14:31:48', '03-10-2024 14:43:46', '03-10-2024 15:59:54', 'OKBP11254', 'None', 'None', 'None', '', '', 'pulsar 150', ''),
(23, '1', '2', 'cancelled', 'break_failure', 'None', 'saibabacolony', 'sakthivelmurgan', 'naveenkumar', '', 'None', '350', '315', '35', '', '', '', '03-10-2024 16:00:45', '', '', 'OSI2536954', 'None', 'None', 'None', '', '', 'Hero honda', ''),
(24, '1', '2', 'cancelled', 'break_failure', 'None', 'saibabacolony', 'sakthivelmurgan', 'naveenkumar', '', 'None', '350', '315', '35', '', '', '', '03-10-2024 16:04:27', '', '', 'OKBP11254', 'None', 'None', 'None', '', '', 'NS 200', ''),
(25, '1', '2', 'cancelled', 'fluid_leaks', 'None', 'saibabacolony', 'sakthivelmurgan', 'naveenkumar', '', 'None', '150', '135', '15', '', '', '', '03-10-2024 16:43:27', '', '', 'OKBP11254', 'None', 'None', 'None', 'None', '', 'NS 200', ''),
(30, '1', '2', 'cancelled', 'break_failure', 'None', 'saibabacolony', 'sakthivelmurgan', 'naveenkumar', '', 'None', '350', '315', '35', '', '', '', '03-10-2024 17:19:18', '', '', 'OKBP11254', 'None', 'None', 'None', 'edrftyhu', '', 'NS 200', ''),
(31, '1', '2', '', 'break_failure', 'None', 'saibaba colony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'None', '350', '315', '35', 'solved', 'amazingg', '4', '03-10-2024 17:29:24', '03-10-2024 17:30:30', '03-10-2024 18:09:56', 'SBI986541', 'None', 'None', 'None', '', 'enable', 'RX 100', ''),
(33, '1', '2', '', 'overheating_engine', 'None', 'saibaba colony', 'sakthivelmurgan', 'naveenkumar', 'accepted', 'None', '200', '180', '20', 'solved', 'terminous', '5', '03-10-2024 18:24:16', '03-10-2024 18:24:51', '03-10-2024 18:25:36', 'IJN0258963', 'None', 'None', 'None', '', 'enable', 'yamaha', ''),
(35, '1', '2', '', 'electrical_issues', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '300', '270', '30', 'solved', 'good', '5', '07-10-2024 16:41:49', '07-10-2024 16:43:25', '07-10-2024 16:43:54', 'OKBP11254', 'None', 'None', 'None', '', 'enable', 'TVS', ''),
(37, '1', '2', '', 'flattire', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '100', '90', '10', 'solved', 'excellent', '5', '07-10-2024 17:11:06', '07-10-2024 17:18:05', '07-10-2024 17:35:09', 'IJN0258963', 'None', 'None', 'None', '', 'enable', 'NS 200', ''),
(38, '1', '2', '', 'break_failure', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '350', '315', '35', 'solved', 'nice', '4', '07-10-2024 18:33:36', '07-10-2024 18:34:24', '07-10-2024 18:35:10', 'IJN0258963', 'None', 'None', 'None', '', 'enable', 'yamaha crux', ''),
(39, '1', '2', '', 'break_failure', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '350', '315', '35', 'solved', 'qqertyuiop', '5', '07-10-2024 18:36:29', '07-10-2024 18:37:21', '07-10-2024 18:37:52', 'SBI986541', 'None', 'None', 'None', '', 'enable', 'shine', ''),
(40, '1', '2', '', 'break_failure', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '350', '315', '35', 'solved', 'good job', '4', '08-10-2024 12:13:28', '08-10-2024 12:13:50', '08-10-2024 12:14:15', 'SBI986541', 'None', 'None', 'None', '', 'enable', 'yamaha crux', ''),
(41, '1', '2', '', 'break_failure', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '350', '315', '35', 'solved', 'good work', '5', '08-10-2024 15:49:36', '08-10-2024 15:51:44', '08-10-2024 15:53:48', 'SBI986541', 'None', 'None', 'None', '', 'enable', 'NS 200', ''),
(45, '1', '2', '', 'battery_issue', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '500', '450', '50', 'solved', 'hiii', '3', '10-10-2024 08:35:17', '10-10-2024 08:42:24', '10-10-2024 08:50:46', 'IJN0258963', 'None', 'None', 'None', '', '', 'NS 150', ''),
(46, '1', '2', '', 'overheating_engine', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '200', '180', '20', 'solved', 'hello', '5', '10-10-2024 08:38:53', '10-10-2024 08:42:24', '10-10-2024 08:50:46', 'OKBP11254', 'None', 'None', 'None', '', '', 'NS 200', ''),
(47, '1', '2', '', 'break_failure', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '350', '315', '35', 'solved', 'poor\r\n', '1', '10-10-2024 08:42:11', '10-10-2024 08:42:24', '10-10-2024 08:50:46', 'OSI2536954', 'None', 'None', 'None', '', '', 'NS 200', ''),
(49, '1', '2', '', 'flattire', 'None', 'saibaba colony', 'sakthivel murugan', 'abiesh kumar', 'accepted', 'None', '100', '90', '10', 'solved', 'fabulous work!', '4', '10-10-2024 14:12:52', '13-10-2024 11:48:00', '13-10-2024 12:33:04', 'OKBP11254', 'None', 'None', 'None', '', 'enable', 'NS 200', ''),
(54, '1', '3', '', 'break_failure', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '350', '315', '35', 'solved', 'awesomeee', '4', '13-10-2024 12:34:13', '13-10-2024 12:35:14', '13-10-2024 12:37:35', 'SBI986541', 'None', 'None', 'None', '', 'enable', 'RE360', ''),
(55, '1', '2', '', 'break_failure', 'None', 'saibaba colony', 'sakthivel murugan', 'abiesh kumar', 'accepted', 'None', '350', '315', '35', 'solved', 'fabulousss', '4', '14-10-2024 10:14:59', '14-10-2024 10:22:44', '14-10-2024 10:31:03', 'SBI986541', 'None', 'None', 'None', '', 'enable', 'NS 150', ''),
(56, '1', '2', '', 'battery_issue', 'None', 'saibaba colony', 'sakthivel murugan', 'abiesh kumar', 'accepted', 'None', '500', '450', '50', 'solved', 'awesome!!!!!', '4', '14-10-2024 10:50:12', '14-10-2024 10:55:48', '14-10-2024 11:32:54', 'SBI986541', 'None', 'None', 'None', '', 'enable', 'TVS 50', 'Re-assigned'),
(57, '1', '3', '', 'electrical_issues', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '300', '270', '30', 'solved', 'gooood', '4', '14-10-2024 11:50:47', '14-10-2024 11:51:28', '14-10-2024 11:53:14', 'SBI986541', 'None', 'None', 'None', '', 'enable', 'shine', 'Re-assigned'),
(58, '1', '3', '', 'fluid_leaks', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', 'accepted', 'None', '150', '135', '15', 'solved', 'super', '4', '14-10-2024 11:53:53', '14-10-2024 11:54:10', '14-10-2024 12:12:46', 'IJN0258963', 'None', 'None', 'None', '', 'enable', 'yamaha crux', 'Re-assigned'),
(59, '1', '3', 'stucked', 'electrical_issues', 'None', 'saibaba colony', 'sakthivel murugan', 'naveenkumar', '', 'None', '300', '270', '30', '', '', '', '17-10-2024 14:38:00', '', '', 'OKBP11254', 'None', 'None', 'None', '', '', 'tesla', '');

-- --------------------------------------------------------

--
-- Table structure for table `userreg`
--

CREATE TABLE `userreg` (
  `id` int(30) NOT NULL,
  `firstname` varchar(100) NOT NULL,
  `lastname` varchar(50) NOT NULL,
  `dob` varchar(50) NOT NULL,
  `gender` varchar(50) NOT NULL,
  `phone` varchar(50) NOT NULL,
  `mail` varchar(50) NOT NULL,
  `address1` varchar(100) NOT NULL,
  `address2` varchar(100) NOT NULL,
  `zipcode` varchar(20) NOT NULL,
  `city` varchar(50) NOT NULL,
  `state` varchar(20) NOT NULL,
  `country` varchar(20) NOT NULL,
  `vehicletype` varchar(50) NOT NULL,
  `vehiclemodel` varchar(50) NOT NULL,
  `vehicleregnumber` varchar(50) NOT NULL,
  `license` varchar(56) NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `profilepicture` varchar(100) NOT NULL,
  `status` varchar(50) NOT NULL,
  `blockstatus` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `userreg`
--

INSERT INTO `userreg` (`id`, `firstname`, `lastname`, `dob`, `gender`, `phone`, `mail`, `address1`, `address2`, `zipcode`, `city`, `state`, `country`, `vehicletype`, `vehiclemodel`, `vehicleregnumber`, `license`, `username`, `password`, `profilepicture`, `status`, `blockstatus`) VALUES
(1, 'sakthivel murugan', 'S', '2002-02-04', 'male', '9894183896', 'jananiasha08@gmail.com', '57, cheran street, bhavani main road', 'saibaba colony', '638004', 'Coimbatore', 'Tamil Nadu', 'India', '2 Wheeler', 'NS 200', 'TN 33 0402', 'li.jpeg', 'sakthi0402', '123456', '20250105_155558.jpg', 'stucked', ''),
(3, 'vairaprakash', 'S', '2002-10-03', 'male', '+919500523719', 'vairaa456@gmail.com', 'Erode', 'saibaba colony', '638004', 'Coimbatore', 'Tamil Nadu', 'India', '2 Wheeler', 'NS 200', 'TN 33 1011', 'li.jpeg', 'vairaa123', '123456', 'user1.jpg', '', ''),
(4, 'vijay', 'r', '2003-10-20', 'male', '+919500523719', 'vijay123@gmail.com', '53, arun street', 'saibaba colony', '638004', 'Coimbatore', 'Tamil Nadu', 'India', '2 Wheeler', 'RX 100', 'TN 33 1011', 'li.jpeg', 'vijay123', '987654', 'user2.jpeg', '', '');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `mechreg`
--
ALTER TABLE `mechreg`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `prizes`
--
ALTER TABLE `prizes`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `problem`
--
ALTER TABLE `problem`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `userreg`
--
ALTER TABLE `userreg`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `mechreg`
--
ALTER TABLE `mechreg`
  MODIFY `id` int(100) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `prizes`
--
ALTER TABLE `prizes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `problem`
--
ALTER TABLE `problem`
  MODIFY `id` int(100) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=60;

--
-- AUTO_INCREMENT for table `userreg`
--
ALTER TABLE `userreg`
  MODIFY `id` int(30) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
