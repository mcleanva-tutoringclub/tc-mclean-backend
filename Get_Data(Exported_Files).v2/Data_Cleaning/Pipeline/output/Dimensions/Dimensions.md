# Pipeline – Dimensions

| Stage | Before (Rows x Columns) | After (Rows x Columns) | Dropped Rows | Dropped Columns | Notes |
|---|---|---|---|---|---|
| Stage 1: Filtered Columns | 1958 x 145 | 1958 x 132 | 0 | 13 | Kept columns listed in pipelines.csv \| Required: 132 \| Found: 132 \| Missing (skipped): 0 |
| Stage 2: Merged Notes | 1958 x 132 | 1550 x 132 | 408 | 0 | Note-split rows of the same record merged into one row |
| Stage 3: Duplicates by Conditions | 1550 x 132 | 1550 x 132 | 0 | 0 | 96 row(s) flagged as duplicates (detect only, nothing removed) |
| Stage 4: Cleaned Data | 1550 x 132 | 1550 x 132 | 0 | 0 | 126 placeholder(s) flagged (not removed) in 126 cell(s) |
| Overall (Raw -> Final) | 1958 x 145 | 1550 x 132 | 408 | 13 |  |

## Stage 1: Required Columns Check

- Required (client list): **132**
- Found in data: **132**
- **Missing – skipped: 0**
- Full list: `Required_Columns_Check.csv`

All required columns were found.

## Stage 1: Filtered Columns

### Dropped columns (13)

1. Enter Your Note Here
2. Student Additional Comments:
3. TCM ATTENDEE DETAILS BELOW:
4. Michelle
5. Katherine
6. Karry
7. Laura
8. Harrison
9. Enrolled
10. Profile Image
11. IP Address
12. Previous Pipeline Status
13. Reason for not enrolling

### Dropped rows (0)

None

## Stage 2: Merged Notes

### Dropped columns (0)

None

### Dropped rows (408)

ID: 361 (x3), 722, 1319, 1584 (x4), 1567, 60, 570, 313, 585, 319 (x2), 554, 991, 158, 909, 787, 790 (x2), 567, 916 (x4), 1712, 1209, 801 (x2), 1207 (x2), 348, 372, 1144 (x3), 1161, 524 (x3), 1042, 973 (x2), 294, 360, 1002, 128, 1159 (x2), 1257, 581, 1167, 1394 (x2), 364 (x3), 970 (x5), 335, 1109, 1211, 1155 (x2), 1151 (x2), 633, 357, 1162, 1184, 300 (x3), 735 (x2), 320, 1147 (x2), 1413 (x2), 1148 (x5), 1138, 81, 1219 (x2), 1130, 1502, 1202, 1404, 1238 (x2), 643 (x3), 1191, 1172 (x2), 1170, 1199, 1178 (x2), 1465, 1183 (x2), 1180, 1193, 1113, 1120 (x5), 1208, 418, 1171 (x3), 833 (x3), 1445, 1231 (x2), 958, 1792, 1397, 1216 (x2), 1241, 1143, 232, 1224, 631 (x4), 327 (x3), 586, 1168, 1082 (x3), 347 (x4), 486, 332, 531, 306, 1139, 248, 187 (x2), 1243 (x2), 1283 (x3), 105, 1318 (x2), 1275 (x2), 342, 391, 95 (x2), 1263, 359 (x3), 736, 377 (x2), 352 (x4), 778, 407 (x3), 380, 1250, 1265 (x3), 138 (x2), 1278 (x3), 1281, 133 (x2), 1197, 45, 1325, 148, 1289, 658, 1273 (x2), 1430, 53, 353, 354 (x3), 1296, 356, 550, 1212, 624, 1302, 368, 255, 1287, 63, 1303, 378, 390 (x2), 416, 149, 1333 (x2), 1298, 111, 1337 (x2), 336, 333, 1332, 370, 1355 (x2), 678, 655, 630, 12, 1297, 77, 118, 172, 252, 33, 349, 620, 1221, 953, 340, 351, 565 (x3), 1185 (x3), 1253, 1544, 1392, 1160, 1418, 1341 (x3), 1391 (x2), 1425, 1373, 1414, 1366 (x3), 1400 (x2), 1383 (x2), 1374, 1426, 1447, 1462, 1129, 1235, 940 (x2), 1468, 1225, 1444, 1437, 1470, 1507, 1486, 1483, 1464, 1503 (x3), 1485 (x3), 1513, 1669, 1479 (x2), 1531, 1482, 1501, 1291 (x2), 1538, 1520, 1555 (x2), 1511, 1535, 1524, 1150, 1343, 1536, 1553 (x2), 1543 (x3), 1552, 1650, 1606, 1583, 1610 (x5), 1545 (x3), 1668, 1633 (x2), 1651, 1652, 1640 (x2), 1677, 1703, 1697, 1702, 1664, 1723, 1473, 1727, 1732, 1744, 1790, 1815 (x2), 1709 (x2), 1759 (x2), 1563, 1769, 1682 (x2), 1752 (x2), 1794, 569 (x3), 1771, 1826, 1725, 1798, 1800, 1812, 1849, 1634 (x2), 1799, 1827 (x2), 1821, 274, 1848, 1854, 1472, 908 (x4), 1838, 1842

## Stage 3: Duplicates by Conditions

### Dropped columns (0)

None

### Dropped rows (0)

None

## Stage 4: Cleaned Data

### Dropped columns (0)

None

### Dropped rows (0)

None
