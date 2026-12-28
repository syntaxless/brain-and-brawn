# Putting the table room on DreamHost

Shared hosting is enough. You do this once. It uses `table.brainandbrawnrpg.com` as the address.

## 1. Make the address and the database (DreamHost panel)

1. Add the subdomain `table.brainandbrawnrpg.com` as a website, with PHP 8.1 or newer.
   ([DreamHost's guide](https://help.dreamhost.com/hc/en-us/articles/215457827-Adding-a-subdomain))
2. On the MySQL Databases page, create a database and a user. Use `mysql.brainandbrawnrpg.com`
   as the hostname. ([Guide](https://help.dreamhost.com/hc/en-us/articles/221691727-Creating-a-MySQL-database))

## 2. Point the domain at it (Porkbun)

The domain's DNS is at Porkbun, so add two **A records** there, using the IP addresses DreamHost shows:

| Host  | Points to                       |
|-------|---------------------------------|
| table | the subdomain's IP              |
| mysql | the MySQL hostname's IP         |

Leave every other record alone: they serve the main website.
([Why](https://help.dreamhost.com/hc/en-us/articles/215730267-Access-a-database-before-pointing-DNS-to-DreamHost))
It can take a few hours to start working.

## 3. Upload

1. Unzip `table-room-upload.zip`.
2. Copy `config.sample.php` to `config.php`. Fill in the database name, user and password, and pick a
   setup password of 12 or more characters.
3. Upload all the files, including the hidden `.htaccess`, into the `table.brainandbrawnrpg.com` folder.
4. In the DreamHost panel, add the free Let's Encrypt certificate for the subdomain.

## 4. Make the invite links

Open `https://table.brainandbrawnrpg.com`, type your setup password and tap **Make links**.
Save the Steward link for yourself and send players the other one. On iPhone:
Share, then Add to Home Screen.

Making links again cancels the old ones and keeps the characters and chat.

## Good to know

- There are no player accounts. Anyone with the players' link can open and edit any character,
  so send it only to your group.
- Only the Steward link sees private rolls, and the server makes every roll.
- To back up, export the database from phpMyAdmin in the DreamHost panel.
