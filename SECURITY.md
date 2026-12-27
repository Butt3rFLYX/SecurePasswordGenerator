# Security policy

## Reporting a vulnerability

Please do not report vulnerabilities in a public issue. Use one of these ways instead:

* *Report a vulnerability* in the **Security** tab of this repository
* email to **contact@mak8tech.com**

Please do not send real passwords. You will get an answer within 14 days.

Fixes are made on the `main` branch.

## What is in scope

* generating passwords and checking the length you enter (`password_generator.py`)
* for example: passwords that are predictable, or that do not contain every selected character type

## Limits you should know

* The password is shown in the terminal. It can stay visible in the scroll history, and other people may see your screen.
* The program does not save passwords. Use a password manager to store them.
* Lengths from 4 characters are allowed, but short passwords are weak. The default length is 12; longer is better.
* The program does not check whether a password has appeared in a data breach.
