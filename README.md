# AirBnB Clone - The Console

## Project Description

This is the first step of the AirBnB Clone project. It implements a command-line interpreter (console) to manage AirBnB objects such as Users, Places, States, Cities, Amenities, and Reviews. The console enables creation, retrieval, updating, and deletion of objects, persisting them to a JSON file.

This project is the foundation for subsequent steps: HTML/CSS templating, database storage, API, and front-end integration.

## Command Interpreter

### How to Start

```bash
./console.py
```

Or in non-interactive mode:

```bash
echo "help" | ./console.py
```

### How to Use

Once started, the console shows the `(hbnb)` prompt and accepts the following commands:

| Command | Description |
|---------|-------------|
| `help` | Display help information |
| `quit` | Exit the console |
| `EOF` | Exit the console (Ctrl+D) |
| `create <class>` | Create a new instance of a class |
| `show <class> <id>` | Print string representation of an instance |
| `destroy <class> <id>` | Delete an instance |
| `all [class]` | Print all instances, optionally filtered by class |
| `update <class> <id> <attr> <value>` | Update an attribute of an instance |

### Supported Classes

- `BaseModel`
- `User`
- `State`
- `City`
- `Amenity`
- `Place`
- `Review`

### Examples

```bash
$ ./console.py
(hbnb) create User
6cf3baab-d7d6-4b5b-9f56-87a3c3b8a2c8
(hbnb) show User 6cf3baab-d7d6-4b5b-9f56-87a3c3b8a2c8
[User] (6cf3baab-d7d6-4b5b-9f56-87a3c3b8a2c8) {'id': '6cf3baab-...', ...}
(hbnb) all User
["[User] (6cf3baab-...) {...}"]
(hbnb) update User 6cf3baab-d7d6-4b5b-9f56-87a3c3b8a2c8 email "test@mail.com"
(hbnb) destroy User 6cf3baab-d7d6-4b5b-9f56-87a3c3b8a2c8
(hbnb) quit
$
```

Non-interactive mode:

```bash
$ echo "create BaseModel" | ./console.py
(hbnb) 49faff9a-6318-451f-87b6-910505c55907
(hbnb)
```

## File Structure

```
alu-AirBnB_clone/
├── AUTHORS
├── README.md
├── console.py
├── models/
│   ├── __init__.py
│   ├── base_model.py
│   ├── user.py
│   ├── state.py
│   ├── city.py
│   ├── amenity.py
│   ├── place.py
│   ├── review.py
│   └── engine/
│       ├── __init__.py
│       └── file_storage.py
└── tests/
    ├── __init__.py
    └── test_models/
        ├── __init__.py
        ├── test_base_model.py
        ├── test_user.py
        ├── test_state.py
        ├── test_city.py
        ├── test_amenity.py
        ├── test_place.py
        ├── test_review.py
        └── test_engine/
            ├── __init__.py
            └── test_file_storage.py
```

## Authors

See [AUTHORS](AUTHORS) file.
