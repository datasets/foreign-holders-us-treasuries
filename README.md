China has more than halved its holdings of US Treasuries since 2013, to $559 billion, and now holds less than Japan ($1.09 trillion) and the UK ($945 billion). How much US government debt each major foreign country holds, every month since 2000, from the US Treasury. Updated monthly.

## What stands out

- **China is selling.** Mainland China held $1.32 trillion of Treasuries at its peak in November 2013 and $559 billion in October 2026; it was the largest foreign holder from September 2008 to May 2019, apart from nine months when Japan led.
- **Japan and Britain lead.** Japan held $1.09 trillion and the UK $945 billion in October 2026; the UK's holdings have nearly tripled since mid-2019 ($341 billion), much of it held in London custody for investors elsewhere.
- **Private buyers have replaced central banks.** Foreigners held $9.3 trillion in all in October 2026, but foreign governments and central banks held $3.7 trillion of it (40%), down from 71% in 2013.

## Data

### data/foreign-holders-us-treasuries.csv

One row per month and holder, March 2000 to the latest month: the largest foreign holders each month (17 to 45 of them; about 20 in the months after the latest December), plus aggregates (grand total, all other, foreign official holdings split into bills and bonds and notes, and the oil exporters and Caribbean banking centers groups the Treasury showed until they were discontinued), and a flag for months that start a new series.

## Caveats

- **Custody, not ownership.** Holdings are attributed to the country where securities are held in custody, so financial centres (the UK, Belgium, Luxembourg, the Cayman Islands) hold Treasuries owned by investors elsewhere, and some Chinese holdings may sit in Belgium.
- **Series breaks.** Before 2012 the level was reset each June to an annual survey, so holdings jump between May and June in those years; check the `series_break` column before comparing across them.
- **The UK line** included the Channel Islands and the Isle of Man until February 2016; Belgium includes Luxembourg before June 2002 (shown as Belgium-Luxembourg).
- **Who is listed changes**: only the largest holders each month are shown individually.

## Source and licence

Source: US Department of the Treasury, Treasury International Capital (TIC) system, "Major Foreign Holders of Treasury Securities": history file (mfhhis01.csv, 2000-2025) and Table 5 (latest 13 months, which carries revisions), https://ticdata.treasury.gov/resource-center/data-chart-center/tic/Documents/, downloaded 19 December 2026.

Licence: public domain, a work of the US federal government. Please credit the US Treasury.

## Upkeep

Updated monthly: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches both files on the 22nd of each month, rebuilds the CSV and commits it after the data gate passes.
