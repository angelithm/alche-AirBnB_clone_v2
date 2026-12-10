# AirBnB clone - The console

## Description
This is the first step of an AirBnB clone. It defines the objects of the
application (users, states, cities, places, amenities and reviews), saves them
in a JSON file, and lets you manage them from a command line.

## The command interpreter
The command interpreter (the "console") is a small program that waits for you
to type a command, runs it, and waits for the next one.

### How to start it
Interactive mode:

    $ ./console.py
    (hbnb)

Non-interactive mode:

    $ echo "help" | ./console.py

### How to use it
| Command | What it does |
|---|---|
| `create <class>` | Creates an object and prints its id |
| `show <class> <id>` | Prints one object |
| `all [<class>]` | Prints all objects, or all of one class |
| `update <class> <id> <name> "<value>"` | Sets one attribute |
| `destroy <class> <id>` | Deletes one object |
| `help [<command>]` | Explains the commands |
| `quit` or Ctrl+D | Leaves the console |

Classes: `BaseModel`, `User`, `State`, `City`, `Amenity`, `Place`, `Review`.

### Examples
Replace `<id>` with the id printed by `create`.

    (hbnb) create User
    <id>
    (hbnb) update User <id> first_name "Betty"
    (hbnb) show User <id>
    (hbnb) all User
    (hbnb) destroy User <id>
    (hbnb) show User <id>
    ** no instance found **

## Running the tests

    $ python3 -m unittest discover tests

## Authors
See the `AUTHORS` file.

## MySQL storage
Set up the databases once:

    $ cat setup_mysql_dev.sql | sudo mysql
    $ cat setup_mysql_test.sql | sudo mysql

The storage is chosen with environment variables. Without them, objects are
saved in `file.json`. To use the database:

    $ export HBNB_TYPE_STORAGE=db HBNB_MYSQL_HOST=localhost
    $ export HBNB_MYSQL_USER=hbnb_dev HBNB_MYSQL_PWD=hbnb_dev_pwd
    $ export HBNB_MYSQL_DB=hbnb_dev_db
    $ python3 console.py

Setting `HBNB_ENV=test` deletes all tables at start. Use it only with the
test database.
