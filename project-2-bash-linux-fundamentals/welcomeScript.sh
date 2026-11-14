#!/usr/bin/env bash
# Interactive Bash exercise: collect a name and chapter number.

read -r -p "What is your name? " name
read -r -p "What chapter are you on in Linux Basics for Hackers? " chapter

printf 'Welcome %s to Chapter %s of Linux Basics for Hackers!\n' "$name" "$chapter"
