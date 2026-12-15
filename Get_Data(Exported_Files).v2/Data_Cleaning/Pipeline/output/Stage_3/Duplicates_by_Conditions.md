# Pipeline – Stage 3: Duplicates by Conditions

- Input file: `Stage_2/Merged_Notes.csv`
- Rows checked: **1550** (detect only, nothing removed)
- Rows flagged across all blocks: **96**
- Output file: `Duplicates_by_Conditions.csv`

## Filter: Block A: Primary Contact Email + Secondary Contact Email

- Duplicate groups: **42**
- Duplicate rows: **87**

| Group | Unique ID | ID | Primary Contact First Name | Primary Contact Last Name | Web Inquiry - Student Name | Date Added | Primary Contact Email | Secondary Contact Email |
|---|---|---|---|---|---|---|---|---|
| 1 | 5K1L7PU | 361 | Jakia | Khan | nan | 3-8-2022 06:46 PM (EST) | mouneekhan@gmail.com | aniszkhan@gmail.com |
| 1 | 5JU47PU | 1660 | Jakia | Khan | nan | 9-25-2025 02:31 PM (EST) | mouneekhan@gmail.com | aniszkhan@gmail.com |
| 2 | 5KO07PU | 560 | Omar | Baker | nan | 6-20-2022 12:41 PM (EST) | obaker.md@gmail.com | behnazbaker@gmail.com |
| 2 | 5J6D7PU | 1413 | Omar | Baker | Aya, roya and ilah Baker | 9-24-2024 03:49 PM (EST) | obaker.md@gmail.com | behnazbaker@gmail.com |
| 3 | 5KOA7PU | 570 | Kiran | Kolluri | Asha Kolluri | 6-28-2022 06:06 PM (EST) | skyhawk44x@outlook.com | neelimakolluri@gmail.com |
| 3 | 5J4J7PU | 1475 | Kiran | Kolluri | Arya | 12-11-2024 09:55 PM (EST) | skyhawk44x@outlook.com | neelimakolluri@gmail.com |
| 4 | 5KM17PU | 585 | Rich | Jordan | Macy Jordan | 7-19-2022 01:36 PM (EST) | dickeyjordan@outlook.com | runwsj@yahoo.com |
| 4 | 5J427PU | 1490 | Rich | Jordan | Ada Jordan | 1-13-2025 03:08 PM (EST) | dickeyjordan@outlook.com | runwsj@yahoo.com |
| 5 | 5KHD7PU | 801 | Sherry | Robertson | nan | 3-9-2023 12:33 PM (EST) | sherry_robertson@yahoo.com | rjm2314@yahoo.com |
| 5 | 5JAS7PU | 1316 | Sherry | Robertson | Sophie Magalski | 6-3-2024 07:29 PM (EST) | sherry_robertson@yahoo.com | rjm2314@yahoo.com |
| 6 | 5JFS7PU | 1144 | Jeff | Porter | Bennett | 11-15-2023 08:21 PM (EST) | jeff.jrp5v@gmail.com | porter.sara@gmail.com |
| 6 | 5J8R7PU | 1403 | Jeff | Porter | Elizabeth (Lily) Porter | 9-14-2024 12:35 PM (EST) | jeff.jrp5v@gmail.com | porter.sara@gmail.com |
| 7 | 5K4X7PU | 225 | Nadia | Veronika | nan | 11-22-2021 05:13 PM (EST) | nadiavkarimi@gmail.com | karimifive@gmail.com |
| 7 | 5K237PU | 283 | Nadia | Veronika | nan | 1-6-2022 05:54 PM (EST) | nadiavkarimi@gmail.com | karimifive@gmail.com |
| 8 | 5J897PU | 1353 | Douglas | Freeman | Helonna Freeman | 7-15-2024 12:35 PM (EST) | doug_ice@hotmail.com | afreeman02@yahoo.com |
| 8 | 5K357PU | 289 | Douglas | Freeman | nan | 1-10-2022 03:45 PM (EST) | doug_ice@hotmail.com | afreeman02@yahoo.com |
| 9 | 5JUT7PU | 1557 | Sophia | Suarez | nan | 4-12-2025 01:49 PM (EST) | sleesuarez@gmail.com | casuarez@gmail.com |
| 9 | 5J9D7PU | 1297 | Sophia | Suarez | Gabriel Suarez | 5-16-2024 11:25 PM (EST) | sleesuarez@gmail.com | casuarez@gmail.com |
| 10 | 5KIA7PU | 706 | Albert | Caputo | nan | 12-7-2022 05:47 PM (EST) | aj.caputo2@gmail.com | ajannie@me.com |
| 10 | 5JV47PU | 1536 | Albert | Caputo | nan | 3-9-2025 04:49 PM (EST) | aj.caputo2@gmail.com | ajannie@me.com |
| 11 | 5K3G7PU | 300 | Timothy | Morrison | Calvin | 1-18-2022 12:44 PM (EST) | timothyamorrison@gmail.com | bethanypoulos@gmail.com |
| 11 | 5JPA7PU | 1838 | Timothy | Morrison | nan | 10-5-2026 04:40 PM (EST) | timothyamorrison@gmail.com | bethanypoulos@gmail.com |
| 12 | 5JES7PU | 1108 | Katie | Thompson | nan | 11-1-2023 08:15 PM (EST) | kwatthomps@gmail.com | irby@me.com |
| 12 | 5J537PU | 1527 | Katie | Thompson | Irby Thompson | 2-22-2025 12:11 PM (EST) | kwatthomps@gmail.com | irby@me.com |
| 13 | 5K0G7PU | 320 | Maureen | Ruthman | nan | 2-1-2022 12:33 PM (EST) | mruthman@mbh.com | jmurphy@washingtonworkplace.com |
| 13 | 5J5Z7PU | 1431 | Maureen | Ruthman | Meira Murphy | 10-7-2024 05:20 PM (EST) | mruthman@mbh.com | jmurphy@washingtonworkplace.com |
| 14 | 5JFM7PU | 1138 | Stephanie | Milner | Clara Milner | 11-9-2023 02:46 PM (EST) | stephdecker@hotmail.com | martinlmilner@hotmail.com |
| 14 | 5J867PU | 1350 | Stephanie | Milner | Clara Milner | 7-12-2024 11:04 AM (EST) | stephdecker@hotmail.com | martinlmilner@hotmail.com |
| 15 | 5JBN7PU | 1219 | Patricia | Burns | Cassandra Burns | 2-21-2024 12:34 PM (EST) | pfuentesburns@outlook.com | patrick.burns1@outlook.com |
| 15 | 5J767PU | 1442 | Patricia | Burns | Cassandra | 10-26-2024 11:50 AM (EST) | pfuentesburns@outlook.com | patrick.burns1@outlook.com |
| 16 | 5J8S7PU | 1404 | Jacob | Krawitz | Avery Krawitz | 9-16-2024 04:09 PM (EST) | krawitzj@gmail.com | blakeg75@gmail.com |
| 16 | 5JA17PU | 1289 | Jacob | Krawitz | Avery Krawitz | 5-7-2024 06:13 PM (EST) | krawitzj@gmail.com | blakeg75@gmail.com |
| 16 | 5J4G7PU | 1472 | Jacob | Krawitz | Sophie | 12-9-2024 02:32 PM (EST) | krawitzj@gmail.com | blakeg75@gmail.com |
| 17 | 5JEN7PU | 1199 | Charleen | Gust | nan | 1-25-2024 08:59 PM (EST) | chrisgust@mac.com | chrisgust@mac.com |
| 17 | 5JAQ7PU | 1314 | Charleen | Gust | Adam Gust | 6-2-2024 12:00 PM (EST) | chrisgust@mac.com | chrisgust@mac.com |
| 18 | 5JGM7PU | 1046 | Jennifer | Yu | nan | 9-25-2023 02:08 PM (EST) | jennwyu@gmail.com | philip.w.yu@gmail.com |
| 18 | 5K6U7PU | 166 | Jennifer | Yu | nan | 10-6-2021 04:50 PM (EST) | jennwyu@gmail.com | philip.w.yu@gmail.com |
| 19 | 5J797PU | 1445 | Todd | Youngdahl | nan | 10-30-2024 06:48 PM (EST) | tyoungdahl@verizon.net | lyoungdahl@verizon.net |
| 19 | 5JSI7PU | 1698 | Todd | Youngdahl | nan | 11-16-2025 01:44 PM (EST) | tyoungdahl@verizon.net | lyoungdahl@verizon.net |
| 20 | 5KCI7PU | 914 | Peter | Andrews | Victoria Andrews | 6-30-2023 07:56 AM (EST) | peter1414@gmail.com | klzacharias@gmail.com |
| 20 | 5J7U7PU | 1370 | Peter | Andrews | Gabriel Andrews | 8-3-2024 11:37 AM (EST) | peter1414@gmail.com | klzacharias@gmail.com |
| 21 | 5K5L7PU | 153 | Dan | Gao | nan | 9-23-2021 05:02 PM (EST) | gaodan110@gmail.com | wang18911390550@gmail.com |
| 21 | 5J5U7PU | 1426 | Dan | Gao | Enzo wang | 10-4-2024 03:00 PM (EST) | gaodan110@gmail.com | wang18911390550@gmail.com |
| 22 | 5JXY7PU | 486 | James | Boiani | nan | 5-25-2022 11:42 AM (EST) | jboiani@gmail.com | happykaybailey@gmail.com |
| 22 | 5JT67PU | 1626 | James | Boiani | nan | 8-7-2025 01:37 PM (EST) | jboiani@gmail.com | happykaybailey@gmail.com |
| 23 | 5KN17PU | 621 | Van | Cohen | nan | 9-11-2022 06:31 PM (EST) | vandao27@yahoo.com | mjcohen333@yahoo.com |
| 23 | 5JUA7PU | 1634 | Van | Cohen | nan | 8-17-2025 03:34 PM (EST) | vandao27@yahoo.com | mjcohen333@yahoo.com |
| 24 | 5J467PU | 1494 | Aisulu | Nurgozha | Sophia Sailau | 1-16-2025 12:37 PM (EST) | anurgozha@gmail.com | adilsailau@gmail.com |
| 24 | 5KD87PU | 908 | Aisulu | Nurgozha | Sophia Saialu | 6-21-2023 02:52 PM (EST) | anurgozha@gmail.com | adilsailau@gmail.com |
| 25 | 5K5Z7PU | 135 | Raha | Rahebi | Gavan Nasr | 9-8-2021 07:56 PM (EST) | rahebi12@gmail.com | hnasr12@gmail.com |
| 25 | 5J9K7PU | 1304 | Raha | Rahebi | Gavan Nasr | 5-21-2024 09:41 AM (EST) | rahebi12@gmail.com | hnasr12@gmail.com |
| 26 | 5K6J7PU | 187 | Emily | Foster | Henry Foster | 10-27-2021 06:33 PM (EST) | emilyhfoster@gmail.com | davidfoster913@gmail.com |
| 26 | 5JTZ7PU | 1655 | Emily | Foster | nan | 9-17-2025 10:01 PM (EST) | emilyhfoster@gmail.com | davidfoster913@gmail.com |
| 27 | 5KKK7PU | 692 | Shadan | Nasibdar | nan | 11-19-2022 12:53 PM (EST) | shadan.sayed@gmail.com | habib.nasibdar@gmail.com |
| 27 | 5JV57PU | 1537 | Shadan | Nasibdar | nan | 3-10-2025 02:32 PM (EST) | shadan.sayed@gmail.com | habib.nasibdar@gmail.com |
| 28 | 5K1J7PU | 359 | Cory | Folliard | Reilly Folliard | 3-8-2022 10:13 AM (EST) | coryfolliard@yahoo.com | robfolliard@gmail.com |
| 28 | 5J4S7PU | 1484 | Cory | Folliard | Caitlin Folliard | 1-7-2025 01:10 PM (EST) | coryfolliard@yahoo.com | robfolliard@gmail.com |
| 29 | 5K1C7PU | 352 | Betty | Dinarte | nan | 3-4-2022 12:43 PM (EST) | bmomenian@gmail.com | victordinarte@yahoo.com |
| 29 | 5JB97PU | 1237 | Betty | Dinarte | Bianca Dinarte | 3-5-2024 02:21 PM (EST) | bmomenian@gmail.com | victordinarte@yahoo.com |
| 30 | 5KGQ7PU | 778 | Katherine | Sleasman | nan | 2-15-2023 06:04 PM (EST) | ksleasman24@gmail.com | tmjkl81@gmail.com |
| 30 | 5J9I7PU | 1302 | Katherine | Sleasman | 3409 Wilson Blvd, 305 | 5-20-2024 09:04 PM (EST) | ksleasman24@gmail.com | tmjkl81@gmail.com |
| 31 | 5K747PU | 80 | Amanda | Sheckman | nan | 7-16-2021 09:57 AM (EST) | amandasheckman@gmail.com | j2sheck@gmail.com |
| 31 | 5JAE7PU | 1334 | Amanda | Sheckman | nan | 6-24-2024 07:19 PM (EST) | amandasheckman@gmail.com | j2sheck@gmail.com |
| 32 | 5JYF7PU | 407 | Massie | Soltani | nan | 4-7-2022 06:51 PM (EST) | hamidehsoltani@outlook.com | ahmad.soltani-ahmadi@outlook.com |
| 32 | 5J9M7PU | 1306 | Massie | Soltani | Cyrus Soltani | 5-22-2024 05:19 PM (EST) | hamidehsoltani@outlook.com | ahmad.soltani-ahmadi@outlook.com |
| 33 | 5K5X7PU | 133 | Earl | Pinto | nan | 9-7-2021 01:53 PM (EST) | earlpinto@outlook.com | kerripalmer92@gmail.com |
| 33 | 5JR57PU | 1681 | Earl | Pinto | nan | 10-23-2025 07:46 PM (EST) | earlpinto@outlook.com | kerripalmer92@gmail.com |
| 34 | 5K5G7PU | 148 | Glenda | Flores | nan | 9-20-2021 07:53 PM (EST) | gflorespineda@gmail.com | eaglecontractor2019@gmail.com |
| 34 | 5JUK7PU | 1644 | Glenda | Flores | nan | 9-2-2025 02:32 PM (EST) | gflorespineda@gmail.com | eaglecontractor2019@gmail.com |
| 34 | 5JD77PU | 1179 | Glenda | Flores | Ambar Flores | 1-7-2024 10:15 PM (EST) | gflorespineda@gmail.com | eaglecontractor2019@gmail.com |
| 35 | 5JSY7PU | 1618 | Raymond | Touomou | nan | 7-22-2025 04:08 PM (EST) | rtouomou@gmail.com | rtouomou@clin-expert.com |
| 35 | 5KB67PU | 962 | Raymond | Touomou | nan | 8-5-2023 12:23 PM (EST) | rtouomou@gmail.com | rtouomou@clin-expert.com |
| 36 | 5K4V7PU | 255 | Quatrina | Amirullah | nan | 12-6-2021 05:35 PM (EST) | quatrinaamirullah@gmail.com | eamirullah@hotmail.com |
| 36 | 5J7E7PU | 1450 | Quatrina | Amirullah | Fay Amirullah | 11-1-2024 02:17 PM (EST) | quatrinaamirullah@gmail.com | eamirullah@hotmail.com |
| 37 | 5K4U7PU | 254 | Shana | Rothman | nan | 12-6-2021 02:55 PM (EST) | shana.rothman@gmail.com | msrothman@yahoo.com |
| 37 | 5J8Z7PU | 1379 | Shana | Rothman | Drew Rothman | 8-16-2024 01:34 PM (EST) | shana.rothman@gmail.com | msrothman@yahoo.com |
| 38 | 5JAD7PU | 1333 | Amy | Rowe | Nadia Rowe | 6-23-2024 09:14 PM (EST) | amy.b.rowe@gmail.com | trentrowe@gmail.com |
| 38 | 5J517PU | 1525 | Amy | Rowe | Nadia Rowe | 2-20-2025 01:26 PM (EST) | amy.b.rowe@gmail.com | trentrowe@gmail.com |
| 38 | 5JU67PU | 1662 | Amy | Rowe | nan | 9-25-2025 07:32 PM (EST) | amy.b.rowe@gmail.com | trentrowe@gmail.com |
| 39 | 5JAC7PU | 1332 | Steven | Hearne | nan | 6-19-2024 02:58 PM (EST) | stevekelleyhearne@gmail.com | stevekelleyhearne@gmail.com |
| 39 | 5JNY7PU | 1822 | Steven | Hearne | nan | 9-1-2026 03:04 PM (EST) | stevekelleyhearne@gmail.com | stevekelleyhearne@gmail.com |
| 40 | 5J7Y7PU | 1374 | Monika | McKenzie | Spencer McKenzie | 8-7-2024 08:50 AM (EST) | monikaprakash@yahoo.com | m.a.mckenzie@hotmail.com |
| 40 | 5JGN7PU | 1047 | Monika | McKenzie | Spencer | 9-25-2023 04:42 PM (EST) | monikaprakash@yahoo.com | m.a.mckenzie@hotmail.com |
| 41 | 5J4F7PU | 1503 | Katie | McKnight | Eva McKnight | 1-22-2025 05:20 PM (EST) | katie.winstanley@gmail.com | mcknight.brian@gmail.com |
| 41 | 5JRR7PU | 1671 | Katie | McKnight | nan | 10-1-2025 02:44 PM (EST) | katie.winstanley@gmail.com | mcknight.brian@gmail.com |
| 42 | 5KO97PU | 569 | Andrea | Woodward | Lily Woodward | 6-28-2022 01:05 PM (EST) | behr_andrea@yahoo.com | woodwardjames@yahoo.com |
| 42 | 5JR17PU | 1773 | Andrea | Woodward | nan | 5-14-2026 07:24 PM (EST) | behr_andrea@yahoo.com | woodwardjames@yahoo.com |

## Filter: Block B: Primary Contact First Name + Primary Contact Last Name + Secondary Contact First Name + Secondary Contact Last Name

- Duplicate groups: **4**
- Duplicate rows: **9**

| Group | Unique ID | ID | Primary Contact First Name | Primary Contact Last Name | Web Inquiry - Student Name | Date Added | Secondary Contact First Name | Secondary Contact Last Name |
|---|---|---|---|---|---|---|---|---|
| 1 | 5KLX7PU | 581 | Sheena | Patel | Shailen | 7-15-2022 11:45 AM (EST) | parents | [lastname2] |
| 1 | 5J4Z7PU | 1523 | Sheena | Patel | Shailen patel | 2-13-2025 02:29 PM (EST) | parents | [lastname2] |
| 1 | 5JTL7PU | 1609 | Sheena | Patel | nan | 7-3-2025 01:08 PM (EST) | parents | [lastname2] |
| 2 | 5JAU7PU | 1318 | Melanie | Greer | Oliver Greer | 6-4-2024 11:55 AM (EST) | Tucker | Greer |
| 2 | 5JNN7PU | 1811 | Melanie | Greer | nan | 8-13-2026 04:21 PM (EST) | Tucker | Greer |
| 3 | 5KL07PU | 676 | Melanie | Karageorgos (Donaldson) | nan | 11-1-2022 03:25 PM (EST) | Scott | Donaldson |
| 3 | 5K1U7PU | 274 | Melanie | Karageorgos (Donaldson) | Manoli Karageorgos | 12-27-2021 08:10 PM (EST) | Scott | Donaldson |
| 4 | 5JUV7PU | 1559 | Ratih | Sudharto | Kyle Koay | 4-16-2025 11:15 PM (EST) | Thomas | Koay |
| 4 | 5J917PU | 1381 | Ratih | Sudharto | Kyle Koay | 8-17-2024 04:06 PM (EST) | Thomas | Koay |

## Filter: Block C: (Primary Contact SMS Number or Primary Contact Home Phone or Primary Contact Address) + (Secondary Contact SMS Number or Secondary Contact Home Phone or Secondary Contact Address)

- Duplicate groups: **0**
- Duplicate rows: **0**
