# Butler: inventory and equipment loan system, back end (Java, Spring Boot)

<!-- source: https://github.com/Tianran-W/Butler -->
<!-- section: tools/team-software -->
<!-- about: Java 17 and PostgreSQL back end for tracking shared materials, loans, returns and approvals; general-purpose, with no user interface included. -->

Server side of a web system for tracking shared materials: categories, stock-in, borrowing, returns and loan approvals. It is general-purpose software, not robot code, and the README names no RoboMaster team. The README marks the code as the end of a first iteration (June 2025).

[Repository](https://github.com/Tianran-W/Butler) · Java · license: GPL-3.0 · last change 2025-06-18

## What you need

- Java 17
- Maven (the authors use the one bundled with IntelliJ IDEA; a Maven wrapper is also in the repository)
- PostgreSQL, version not stated
- Spring Boot
- MyBatis-Plus
- Lombok
- Jackson

## Build and run

1. Install Java 17 and PostgreSQL, then create a database named `erp_db`.
2. Clone the code: `git clone https://github.com/Tianran-W/Butler.git`
3. Set the database URL, user name and password in `src/main/resources/application.properties`. The README example uses `localhost:5432`, user `postgres`, password `123456`.
4. Run `src/main/resources/postgresql/db.sql` on `erp_db` to create the tables and insert the initial data.
5. Compile with `mvn clean` and then `mvn compile`. The README says `mvn build`, which is not a standard Maven phase.
6. Start the server with `mvn spring-boot:run`. It listens on port 8080.
7. Check it with a GET request to `/api/getAllMaterial`, which returns the list of all materials.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Tianran-W/Butler/blob/main/readme.md) | Setup steps and API list, in Chinese |
| [`pom.xml`](https://github.com/Tianran-W/Butler/blob/main/pom.xml) | Maven build file with the dependencies |
| [`src/main/resources/application.properties`](https://github.com/Tianran-W/Butler/blob/main/src/main/resources/application.properties) | Database connection and other settings |
| [`src/main/resources/postgresql/db.sql`](https://github.com/Tianran-W/Butler/blob/main/src/main/resources/postgresql/db.sql) | Creates the tables and inserts initial data |
| [`src/main/resources/postgresql/`](https://github.com/Tianran-W/Butler/tree/main/src/main/resources/postgresql) | Also holds `reset.sql` and `testAddUser.sql`, which the README does not explain |
| [`src/main/java/com/example/controller/`](https://github.com/Tianran-W/Butler/tree/main/src/main/java/com/example/controller) | HTTP endpoints for categories, borrowing, returns, approvals and materials |
| [`src/main/java/com/example/service/impl/`](https://github.com/Tianran-W/Butler/tree/main/src/main/java/com/example/service/impl) | Business logic for each function |
| [`src/main/java/com/example/dto/`](https://github.com/Tianran-W/Butler/tree/main/src/main/java/com/example/dto) | Request body formats, needed to call the API |
| [`src/main/java/com/example/entity/`](https://github.com/Tianran-W/Butler/tree/main/src/main/java/com/example/entity) | Classes for borrow requests, categories and materials |
| [`src/main/resources/mapper/`](https://github.com/Tianran-W/Butler/tree/main/src/main/resources/mapper) | MyBatis XML files with the SQL queries |
| [`src/main/java/com/example/ERPApplication.java`](https://github.com/Tianran-W/Butler/blob/main/src/main/java/com/example/ERPApplication.java) | Program entry point |

## Good to know

- This is only the back end. The file list shows no web pages or client, and the README links to none, so you must find or write a user interface.
- Loan flow: a user posts to `/api/addNewBorrow`, an administrator decides through `/api/admin/ApprovalResult`, and the item comes back through `/api/return`. Approval updates the item status and adds a usage record.
- Administrator calls for stock are `/api/admin/materialsCategories` (GET), `/api/admin/materialsNewCategories` (POST) and `/api/admin/addNewMaterials` (POST).
- The README does not mention login or access control, and no file name points to it. Check who can call the `/api/admin/` addresses before putting the server on a shared network.
- The API list names the request body classes but not their fields. Read the files in `dto/` and `entity/` to build valid requests.
- The README shows a `src/test` folder, but the file list has no test files.
- There are approval record files (`ApprovalRecordController.java` and related classes), but the README does not list an endpoint for them.
- Change the example database password `123456` before real use.
- License is GPL-3.0. The last change was on 2025-06-18, and the README names no newer version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
