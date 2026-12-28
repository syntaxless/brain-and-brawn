# Table room

A web table for remote play: chat as your character, shared dice, live sheets and a Steward view.
It is not part of the public website (`pages.yml` leaves out `source/`).

- `table.html` is the page. `live.js` connects it to the server. `server/` is the PHP and MySQL server.
- Demo (sample data, one browser): `python3 source/table-room/build.py out.html`
- Real table: `python3 source/table-room/build.py --kit folder`, then open `folder/START-HERE.html`.

Out of v1: maps, inventory rule checks, automatic boon costs.
