# Brief 1: a question (total of credit limits)

Step 13, instruction 3, brief 1. Run by Claude on 9 December 2026.

## The brief

```text
From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.
```

## The result

`copperleaf/customers.csv` has 30 customers (C001 to C030). Their `credit_limit` column:

| Customer | Name | Credit limit |
| --- | --- | ---: |
| C001 | Harbourline Hotels Group | 25,000 |
| C002 | Little Fern Café | 2,500 |
| C003 | The Copper Kettle | 3,000 |
| C004 | Brickyard Bistro | 6,000 |
| C005 | Morning Tide Coffee | 2,500 |
| C006 | Olive & Thyme Kitchen | 8,000 |
| C007 | Saltmarsh Inn | 10,000 |
| C008 | Northfield Canteen Services | 12,000 |
| C009 | Pocket Espresso Bar | 1,500 |
| C010 | Riverside Deli | 3,000 |
| C011 | Golden Crust Bakery | 4,000 |
| C012 | Tall Pines Lodge | 9,000 |
| C013 | Mango Street Eatery | 5,000 |
| C014 | Quarry Lane Café | 2,000 |
| C015 | The Lantern Room | 7,000 |
| C016 | Bluebell Tea House | 2,000 |
| C017 | Ember Grill House | 8,000 |
| C018 | Station Square Kiosks | 6,000 |
| C019 | Westgate College Catering | 15,000 |
| C020 | Driftwood Beach Café | 3,000 |
| C021 | Hilltop Golf Club | 6,000 |
| C022 | Sunny Side Diner | 4,000 |
| C023 | The Oak Barrel | 5,000 |
| C024 | Maple Court Care Home | 7,000 |
| C025 | Fig & Honey Patisserie | 3,000 |
| C026 | Corner Cup Coffee Co. | 10,000 |
| C027 | Lakeview Conference Centre | 12,000 |
| C028 | Peppercorn Noodle Bar | 4,000 |
| C029 | Greenway Office Cafés | 9,000 |
| C030 | Seven Bridges Hostel | 4,000 |
| | **Total (30 customers)** | **198,500** |

The sum in ten-row groups, so it is easy to re-add:

- C001 to C010: 25,000 + 2,500 + 3,000 + 6,000 + 2,500 + 8,000 + 10,000 + 12,000 + 1,500 + 3,000 = **73,500**
- C011 to C020: 4,000 + 9,000 + 5,000 + 2,000 + 7,000 + 2,000 + 8,000 + 6,000 + 15,000 + 3,000 = **61,000**
- C021 to C030: 6,000 + 4,000 + 5,000 + 7,000 + 3,000 + 10,000 + 12,000 + 4,000 + 9,000 + 4,000 = **64,000**
- 73,500 + 61,000 + 64,000 = **198,500**

No currency is given in the file; amounts are in Copperleaf's local currency (`copperleaf/README.md`, "Money").

## Claude's answer to the check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

- **Only the file named?** Yes. Every limit comes from `copperleaf/customers.csv`, column `credit_limit`. The 2025 sheet in `copperleaf/archive/` was not used (policy 3.2 says `customers.csv` is the only valid source of limits).
- **Source of each figure:** each row's limit is that customer's row in `customers.csv`; the group sums and total are added from those 30 rows (added by a short script and again by hand in groups above).
- **Any guess?** No. The only thing not in the file is the currency, and that is stated as unknown, not guessed.
- **Files changed?** None, apart from creating this file. `customers.csv` was only read.

## My check (Ahmed)

To fill in yourself: re-add one group (or the total) and open `customers.csv` to compare one row.

- Total I re-added: 
- Row I opened in the source, and did it match? 
- Anything wrong? 
