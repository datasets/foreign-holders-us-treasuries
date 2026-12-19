#!/bin/sh
# Download the Treasury's major foreign holders of Treasury securities: the history file (2000 to last December) and
# TIC Table 5 (latest 13 months) into archive/raw/ (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
B=https://ticdata.treasury.gov/resource-center/data-chart-center/tic/Documents
curl -sSf -A "$UA" -o archive/raw/mfhhis01.csv "$B/mfhhis01.csv"
curl -sSf -A "$UA" -o archive/raw/slt_table5.txt "$B/slt_table5.txt"
