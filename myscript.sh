#!/bin/bash

REPORT="system_report.txt"

echo "==============================" > $REPORT
echo " System Report" >> $REPORT
echo "==============================" >> $REPORT
echo "User: $(whoami)" >> $REPORT
echo "Date: $(date)" >> $REPORT
echo "Location: $(pwd)" >> $REPORT
echo "Disk Space:" >> $REPORT
df -h / >> $REPORT
echo "Memory:" >> $REPORT
free -h >> $REPORT
echo "==============================" >> $REPORT

echo "Report saved to $REPORT"
