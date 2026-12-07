# follow_up_finder.py

A Python tool that reads a contact file and then writes a list of who is 
due for a follow-up, making sure to reach out to everyone within 7 days.

## What it does

- Lists contact counts for all pipeline stages
- Checks for duplicate contacts
- Lists contacts who haven't been contacted within 7 days
- Suggests when to reach out to these contacts, avoiding holidays and weekends. 


## How to run it

You need Python 3. Nothing else to install.

1. In a GitHub Codespace, open this repository.
2. run: python3 follow_up_finder.py in the terminal. 
3. It'll read the file sample_contacts.csv and will print the results.

## What it does not do

- Doesn't contact or message anyone.
- Doesn't have any access to my CRM or Linkedin.
- Doesn't modify any record, only reads and interprets.

## Privacy

All items in sample_contacts.csv are fake. Real info about contacts should never
be in this repository. The .gitignore keeps private folders outside of Git.