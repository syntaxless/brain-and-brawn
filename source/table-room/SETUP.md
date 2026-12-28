# Setting up the table room

Run `python3 source/table-room/build.py --kit folder` and follow `folder/START-HERE.html`.
It walks through DreamHost one step per screen. The upload's own `setup.php` then asks for the
database details, saves them, creates the tables and shows the invite links.

- DreamHost only allows databases to be created in its panel, so that part stays manual.
- There are no player accounts. Anyone with the players' link can edit any character.
- Lost links: open the table without a link and type the database password.
- Backups: export the database from phpMyAdmin in the DreamHost panel.
