# Contacts – Dimensions

| Stage | Before (Rows x Columns) | After (Rows x Columns) | Dropped Rows | Dropped Columns | Notes |
|---|---|---|---|---|---|
| Stage 1: Filtered Columns | 2743 x 233 | 2743 x 152 | 0 | 81 | Kept columns listed in contacts.csv \| Required: 152 \| Found: 152 \| Missing (skipped): 0 |
| Stage 2: Merged Notes | 2743 x 152 | 2474 x 152 | 269 | 0 | Note-split rows of the same record merged into one row |
| Stage 3: Duplicates by Conditions | 2474 x 152 | 2474 x 152 | 0 | 0 | 4 row(s) flagged as duplicates (detect only, nothing removed) |
| Stage 4: Cleaned Data | 2474 x 152 | 2474 x 152 | 0 | 0 | 113 placeholder(s) flagged (not removed) in 110 cell(s) |
| Overall (Raw -> Final) | 2743 x 233 | 2474 x 152 | 269 | 81 |  |

## Stage 1: Required Columns Check

- Required (client list): **152**
- Found in data: **152**
- **Missing – skipped: 0**
- Full list: `Required_Columns_Check.csv`

All required columns were found.

## Stage 1: Filtered Columns

### Dropped columns (81)

1. Family Information & Emergency Release Form
2. Student Success Coach
3. Academic Coach
4. Enter Your Note Here
5. Medium of Review
6. Last Card Type
7. Last Card Number (Last 4)
8. Last Card Expiration Month
9. Last CC Status
10. Last Card Expiration Year
11. Last Card Expiration Date
12. Last Invoice #
13. Last Total Invoice Amount
14. Last Charge Amount
15. Total Amount of Unpaid Transactions
16. Owner
17. Score
18. Priority
19. Time Since Last Activity
20. First Campaign Name
21. First Lead Source Name
22. First Medium Name
23. First Content Name
24. First Term Name
25. Last Campaign Name
26. Last Lead Source Name
27. Last Medium Name
28. Last Content Name
29. Last Term Name
30. Referring Page
31. First Contact Date
32. Referral Acknowledged
33. Imported Marketing Source
34. Automations
35. Newsletter opt-in
36. MCL Lead Number
37. TCM Entry Number
38. Newsletter
39. Newsletter (2)
40. Temp - Bulk Mail Status
41. Date Added
42. Spent
43. IP Address
44. Timezone
45. User Agent
46. Profile Image
47. Website
48. Twitter
49. Facebook
50. Instagram
51. Linkedin
52. Create New Pipeline
53. Update Pipeline
54. Sys automation | notes
55. Student Notes (Optional) - Enter any additional information that you would like us to know.
56. Last Note
57. PURL : Policies | School Year & Summer Schedule
58. PURL : Policies | Scheduling & Makeup Sessions
59. PURL : Family Information & Emergency Release Form
60. PURL : Policies | Inclement Weather
61. PURL : Policies | The Tutoring Session
62. PURL : New Pipeline Entry For Parents
63. PURL : Policies | Student Agreements
64. PURL : Policies | Welcome
65. PURL : Policies | Study Hall & Academic Mentorship Policies
66. PURL : Policies | Thank You
67. PURL : New Pipeline Entry For Students
68. PURL : Policies | Setting Students Up For Success
69. PURL : Enrollment Consents & Acknowledgements
70. PURL : Policies | Coronavirus / COVID-19 Waiver
71. PURL : Policies | The TC Way
72. PURL : Student Information & Tutoring Goals Form
73. "PURL : Policies | Tuition, Fees, Pausing Enrollment"
74. PURL : Policies | Student Illnesses
75. PURL : Policies | Center Operating Calendar
76. PURL : Jamestown ES AtoZ Directory Registration
77. PURL : Chesterbrook ES AtoZ Directory Registration
78. PURL : Haycock ES AtoZ Directory Registration
79. PURL : Generic Registration Form Thank You
80. PURL : Jamestown_Haycock ES A2Z Directory Registration | Thank You
81. PURL : Parent and Student Pipeline Thank You Page

### Dropped rows (0)

None

## Stage 2: Merged Notes

### Dropped columns (0)

None

### Dropped rows (269)

Contact ID: 29, 3376 (x4), 1415, 3869, 5408, 4000, 375, 23 (x2), 728, 5707 (x2), 618, 1730, 1560, 1777, 751, 5814, 3850 (x7), 5822, 2015, 5784, 5733, 1273, 1026, 3848, 745, 3969, 1058, 3981, 5840, 5797, 4001 (x2), 5889 (x7), 3800 (x2), 5671, 3926, 1748, 3963, 3920, 283, 5479, 5853 (x3), 6058 (x2), 5809, 22, 120, 5862 (x2), 5334 (x2), 5337, 5940 (x2), 5681, 777 (x2), 5759, 5782, 2030 (x3), 238, 5500 (x2), 6158, 1771 (x2), 3808, 6006, 4931, 6112 (x2), 5537, 217, 5912, 3925, 1134 (x4), 5779, 5848, 5673, 5951, 1287 (x3), 6068, 5279, 5304 (x2), 5716, 5718 (x2), 477 (x2), 5715 (x2), 5871, 5737, 5950, 543 (x3), 5579, 2031 (x2), 5917 (x5), 187 (x2), 5964, 114, 5744, 2045 (x2), 5795, 1681 (x2), 5810, 1837, 3883 (x2), 5820 (x5), 5839, 5502, 3897, 5697 (x4), 5844, 5496 (x3), 5778, 5443 (x2), 5631 (x3), 5786, 5692 (x4), 5887, 5975 (x2), 5933 (x3), 223, 5794, 6098, 6028, 1729, 5796, 5994, 405 (x3), 2025 (x3), 295, 5960, 5854, 5855 (x6), 1835 (x3), 6097, 1522 (x3), 6003 (x2), 5995, 6109, 1758 (x2), 5762, 6023, 5760 (x2), 6021, 5990, 5723 (x2), 5270 (x2), 5662, 6130 (x2), 5829, 3375, 6050 (x4), 6087, 6019, 785 (x2), 6153, 5864 (x4), 6070, 1919, 5861, 5753, 6043, 65, 6147, 5007, 6128, 5949, 6091, 5629 (x3), 678 (x4), 6118, 5663, 5791 (x2), 5971, 6096, 6089, 6154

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
