# Setting up the table room

Run `python3 source/table-room/build.py --kit folder` and follow `folder/START-HERE.html`.
It walks through DreamHost one step per screen. The upload's own `setup.php` then asks for the
database details, a shared Steward password and a name for the first game table, saves them and shows the invite links.
One database holds any number of game tables: the Steward view has a Manage tables button, and
`#tables` after the address opens it too.

- DreamHost only allows databases to be created in its panel, so that part stays manual.
- There are no player accounts. Anyone with the players' link can edit any character.
- Lost links: open `#tables`, type the Steward password and choose New links. Anyone with that
  password can do this for any table.
- The database password also opens `#tables`, and only it can change the Steward password. Don't share it.
- Backups: export the database from phpMyAdmin in the DreamHost panel.
