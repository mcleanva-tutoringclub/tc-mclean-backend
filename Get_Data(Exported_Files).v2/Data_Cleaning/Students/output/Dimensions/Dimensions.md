# Students – Dimensions

| Stage | Before (Rows x Columns) | After (Rows x Columns) | Dropped Rows | Dropped Columns | Notes |
|---|---|---|---|---|---|
| Stage 1: Filtered Columns | 2734 x 545 | 2734 x 460 | 0 | 85 | Kept columns listed in students.csv \| Required: 470 \| Found: 460 \| Missing (skipped): 10 |
| Stage 2: Merged Notes | 2734 x 460 | 2404 x 460 | 330 | 0 | Note-split rows of the same record merged into one row |
| Stage 3: Duplicates by Conditions | 2404 x 460 | 2404 x 460 | 0 | 0 | Duplicate rows merged by condition passes |
| Stage 4: Cleaned Data | 2404 x 460 | 2404 x 460 | 0 | 0 | 117 placeholder(s) flagged (not removed) in 98 cell(s) |
| Overall (Raw -> Final) | 2734 x 545 | 2404 x 460 | 330 | 85 |  |

## Stage 1: Required Columns Check

- Required (client list): **470**
- Found in data: **460**
- **Missing – skipped: 10**
- Full list: `Required_Columns_Check.csv`

### ⚠ Missing (skipped) required columns

| # | Required Column | Closest Column in Data |
|---|---|---|
| 461 | Admission Type 1 | — |
| 462 | Admission Type 2 | — |
| 463 | Admission Type 3 | — |
| 464 | Admission Type 4 | — |
| 465 | Admission Type 5 | — |
| 466 | Admission Type 6 | — |
| 467 | Admission Type 7 | — |
| 468 | Admission Type 8 | — |
| 469 | Admission Type 9 | — |
| 470 | Admission Type 10 | — |

## Stage 1: Filtered Columns

### Dropped columns (85)

1. Enter Your Note Here
2. Blackboard
3. Canvas
4. EdModo
5. Google Classroom
6. Parent Vue
7. Powerschool
8. Schoology
9. Student Vue
10. Other
11. Blackboard User
12. Canvas User
13. EdModo User
14. Google Classroom User
15. Parent Vue User
16. Powerschool User
17. Schoology User
18. Student Vue User
19. Other User
20. Blackboard Password
21. Canvas Password
22. EdModo Password
23. Google Classroom Password
24. Parent Vue Password
25. Powerschool Password
26. Schoology Password
27. Student Vue Password
28. Other Password
29. Essay - Pr.SAT 1
30. Essay - Pr.SAT 4
31. Essay - Pr.SAT 2
32. Essay - Pr.SAT 5
33. Essay - Pr.SAT 3
34. Essay - Pr.SAT 6
35. Essay - Ac.SAT 1
36. Essay - Ac.SAT 2
37. Essay - Ac.SAT 3
38. Essay - Pr.PSAT 1
39. Essay - Ac.PSAT 1
40. Essay - Pr.PSAT 2
41. Essay - Ac.PSAT 2
42. Essay - Pr.PSAT 3
43. Application 1
44. Application 2
45. Application 3
46. Application 4
47. Application 5
48. Application 6
49. Application 7
50. Application 8
51. Application 9
52. Application 10
53. Family Medium of Review
54. Report Cards
55. Imported ABC Family Category
56. Location
57. Profile Image
58. IP Address
59. Unique Identifier
60. Preferred Communication
61. Review Solicitation Ok
62. Medium of Review
63. Emergency Contact Type
64. Emergency Contact Name
65. Emergency Contact Phone
66. Emergency Contact Address
67. Tutoring Club is authorized to secure medical care is necessary for the safety and well-being of this student
68. Parent agrees to assume all costs incurred for emergency care
69. Date emergency release signed
70. Doctor
71. Doctors Phone
72. College Planning
73. Language Arts
74. Math
75. Distance Learning Management
76. Online Course Proctoring
77. ESL/ESOL
78. Summer Preview/Review
79. Study Skills
80. Test Prep
81. TC Schoolwork Support
82. Typing
83. Subject Notes
84. Preferred Tutor(s)
85. Do Not Match Tutor(s)

### Dropped rows (0)

None

## Stage 2: Merged Notes

### Dropped columns (0)

None

### Dropped rows (330)

ID: 2380 (x3), 1954, 1940, 1415, 1818, 1704 (x2), 2771, 2739, 2482, 2465, 2718 (x2), 2571, 1024 (x2), 2696, 2698, 2508, 2651 (x2), 2689, 1888, 1864, 2143 (x3), 1878, 2677, 2666, 2665, 2664, 2520, 2075 (x3), 1534 (x3), 1108 (x2), 737 (x5), 2546 (x2), 967, 2475 (x2), 1631 (x3), 1730 (x2), 2459 (x8), 1523 (x5), 469 (x4), 2030 (x2), 2622, 156, 2609, 2608, 80 (x2), 2612, 1107 (x2), 2591, 150, 2596, 2595, 2574 (x3), 2452, 361 (x3), 2567, 2570, 1183 (x6), 2471 (x3), 2559 (x2), 2097, 2554, 2536, 2443 (x3), 2003 (x3), 2539, 2537, 1731 (x6), 2414 (x2), 1986 (x3), 2270 (x3), 1076, 842 (x4), 1673 (x2), 1404 (x2), 2433 (x2), 1760 (x3), 1323 (x3), 120 (x2), 1979, 1980, 1383, 1382, 2390 (x4), 2498, 2499, 2489 (x3), 541, 1713, 2495 (x2), 2383, 607 (x3), 2411 (x2), 2256 (x2), 2455 (x2), 2457 (x2), 2082 (x7), 2092 (x4), 1490, 834 (x3), 1517, 1735 (x2), 1178, 1732 (x2), 1203, 2418 (x2), 734, 2403 (x2), 2395, 2389 (x2), 1276, 2192, 1725, 2385, 793, 2376 (x2), 1771, 1989, 10, 1969, 2255, 349 (x2), 1874 (x2), 1677, 844, 843, 853 (x2), 1938 (x2), 1939, 2038, 88, 1609 (x2), 559, 682, 172, 680, 681, 2021, 2027, 678, 679 (x2), 675, 671, 670, 668, 133, 665, 654, 664, 663, 661, 660, 658, 659, 657, 656 (x2), 655 (x2), 650 (x2), 647 (x2), 649 (x2), 643 (x4), 645 (x2), 629 (x2), 640 (x4), 641 (x2), 1624, 642 (x2), 635, 875 (x2), 439, 1879, 809, 1711, 1967, 70, 1709, 1532, 1992, 45, 1947 (x2), 1925, 676, 1645, 1680, 1610, 633, 1433, 1434, 714, 1379, 1685, 749, 66, 1381, 1674, 1675, 1676, 1747, 1813, 134, 20, 1729, 1834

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
