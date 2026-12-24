#!/bin/sh
{
  date
  git rev-parse --short HEAD
  make clean
  make grade
} 2>&1 | tee ../results-pgtbl.txt