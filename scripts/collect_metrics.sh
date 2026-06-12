#!/bin/bash

OUTPUT="../data/metrics.txt"

echo "===== SYSTEM REPORT =====" > $OUTPUT

echo "Date: $(date)" >> $OUTPUT

echo "" >> $OUTPUT

echo "UPTIME" >> $OUTPUT
uptime >> $OUTPUT

echo "" >> $OUTPUT

echo "MEMORY" >> $OUTPUT
free -h >> $OUTPUT

echo "" >> $OUTPUT

echo "DISK" >> $OUTPUT
df -h >> $OUTPUT

echo "" >> $OUTPUT

echo "USERS" >> $OUTPUT
who >> $OUTPUT